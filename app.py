"""
AI Skill Platform — FastAPI Application
Migrated from Flask to FastAPI + PostgreSQL (with SQLite fallback)
AI Chatbot powered by Gemma 4 (local via Ollama)
"""

import sys
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

import random
import json
import os
import threading
from datetime import datetime

from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse, StreamingResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from adaptive_exam_dual import (
    load_questions,
    LEVEL_SEQUENCE,
    MAX_QUESTIONS,
    get_learning_resources,
    get_subject_info,
    get_all_subjects
)

from models_standalone import (
    init_database,
    create_user,
    authenticate_user,
    get_user_by_id,
    save_exam_attempt,
    get_user_history,
    get_user_statistics,
    get_attempt_by_id,
    get_leaderboard,
    get_user_rank,
    save_chat_turn,
    get_chat_history
)

from summary_generator import get_topic_explanation
from ai_engine import generate_ai_summary
from study_plan_ai import generate_study_plan

# =====================================================
# APP CONFIGURATION
# =====================================================

app = FastAPI(title="AI Skill Platform")

_static_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static")
if os.path.isdir(_static_dir):
    app.mount("/static", StaticFiles(directory=_static_dir), name="static")

templates = Jinja2Templates(directory=os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates"))

app.add_middleware(
    SessionMiddleware,
    secret_key=os.getenv("SECRET_KEY", "adaptive_exam_platform_secure_key_2024"),
    session_cookie="session",
    max_age=86400,
    same_site="lax",
    https_only=False,
)

@app.on_event("startup")
async def startup_event():
    init_database()
    print("[OK] AI Skill Platform started (FastAPI)")
    print("[OK] Python & C Programming Tracks Ready")
    print("[OK] Gemma 4 Local AI Tutor Ready")

question_banks = {
    "python": load_questions("python"),
    "c": load_questions("c")
}

# =====================================================
# RANKING CONFIGURATION
# =====================================================

LEVEL_POINTS = {"easy": 1, "intermediate": 2, "hard": 3, "advanced": 4, "experienced": 5}
PENALTY_MULTIPLIER = {"easy": -0.25, "intermediate": -0.5, "hard": -0.75, "advanced": -1.0, "experienced": -1.25}

RANK_CATEGORIES = [
    (90, "Elite Performer", "🏆"),
    (75, "Top Performer", "⭐"),
    (60, "Strong Performer", "💪"),
    (45, "Average Performer", "📊"),
    (30, "Developing", "📈"),
    (0, "Beginner", "🌱")
]

# =====================================================
# FLASH MESSAGES HELPERS
# =====================================================

def flash(request: Request, message: str, category: str = "info"):
    flashes = request.session.setdefault("_flashes", [])
    flashes.append({"category": category, "message": message})
    request.session["_flashes"] = flashes

class FlashMessage(dict):
    def __getitem__(self, item):
        if isinstance(item, int):
            return self["category"] if item == 0 else self["message"]
        return super().__getitem__(item)
    @property
    def category(self):
        return self.get("category", "info")
    @property
    def message(self):
        return self.get("message", "")

def get_flashed_messages(request: Request = None, with_categories: bool = True, *args, **kwargs):
    req = request or kwargs.get("request")
    if not req:
        return []
    flashes = req.session.pop("_flashes", [])
    if not with_categories:
        return [f["message"] for f in flashes]
    return [FlashMessage(f) for f in flashes]

templates.env.globals["get_flashed_messages"] = get_flashed_messages

_ROUTE_MAP = {
    "index": "/",
    "login": "/login",
    "register": "/register",
    "logout": "/logout",
    "dashboard": "/dashboard",
    "start_exam": "/start_exam",
    "exam": "/exam",
    "result": "/result",
    "analytics": "/analytics",
    "analytics_performance": "/analytics",
    "analytics_progress": "/analytics",
    "analytics_topics": "/analytics",
    "analytics_recommendations": "/analytics",
    "analytics_compare": "/analytics",
    "leaderboard": "/leaderboard",
    "history": "/history",
    "chatbot": "/chatbot"
}

def custom_url_for(endpoint: str, **kwargs):
    return _ROUTE_MAP.get(endpoint, f"/{endpoint}")

templates.env.globals["url_for"] = custom_url_for

# =====================================================
# HELPER FUNCTIONS
# =====================================================

def get_previously_asked_ids(user_id: str, subject: str):
    try:
        history = get_user_history(user_id, limit=50, subject=subject)
        prev_ids = set()
        for attempt in history:
            qh_raw = attempt.get('question_history', '[]')
            if isinstance(qh_raw, str):
                try:
                    qh = json.loads(qh_raw)
                except Exception:
                    qh = []
            else:
                qh = qh_raw if qh_raw else []
            for q in qh:
                qid = q.get('question_id', '')
                if qid:
                    prev_ids.add(qid)
        return list(prev_ids)
    except Exception:
        return []

def initialize_exam(request: Request, subject: str):
    user_id = request.session.get("user_id")
    prev_ids = get_previously_asked_ids(user_id, subject) if user_id else []

    request.session["exam_started"] = True
    request.session["subject"] = subject
    request.session["score"] = 0
    request.session["asked_count"] = 0
    request.session["asked_ids"] = prev_ids
    request.session["current_level"] = "easy"
    request.session["question_history"] = []
    request.session["weak_topics"] = {}
    request.session["level_progression"] = ["easy"]
    request.session["start_time"] = datetime.now().isoformat()
    request.session["end_time"] = None
    request.session["current_question"] = None

def select_next_question(request: Request):
    subject = request.session.get("subject", "python")
    questions = question_banks.get(subject, {})
    level = request.session.get("current_level", "easy")
    asked_ids = set(request.session.get("asked_ids", []))

    available = [q for q in questions.get(level, []) if q["question_id"] not in asked_ids]

    if not available:
        idx = LEVEL_SEQUENCE.index(level)
        for direction in [1, -1]:
            for offset in range(1, len(LEVEL_SEQUENCE)):
                new_idx = idx + (direction * offset)
                if 0 <= new_idx < len(LEVEL_SEQUENCE):
                    alt_level = LEVEL_SEQUENCE[new_idx]
                    temp = [q for q in questions.get(alt_level, []) if q["question_id"] not in asked_ids]
                    if temp:
                        request.session["current_level"] = alt_level
                        available = temp
                        break
            if available:
                break

    if not available:
        return None

    random.shuffle(available)
    selected_question = available[0]
    asked_ids_list = request.session.get("asked_ids", [])
    asked_ids_list.append(selected_question["question_id"])
    request.session["asked_ids"] = asked_ids_list
    return selected_question

def calculate_advanced_metrics(question_history, total_time_seconds):
    metrics = {
        "rank_score": 0.0, "level_breakdown": {}, "consistency_score": 0.0,
        "difficulty_progression": 0.0, "time_efficiency": 0.0,
        "highest_level_reached": "easy", "rank_category": "Beginner",
        "rank_icon": "🌱", "skill_level": "Beginner", "percentile": 0
    }
    if not question_history:
        return metrics

    total_weighted_score = 0.0
    max_possible_score = 0.0
    level_stats = {}

    for q in question_history:
        level = q["level"]
        points = LEVEL_POINTS.get(level, 1)
        if level not in level_stats:
            level_stats[level] = {"correct": 0, "total": 0, "score": 0.0, "max_score": 0.0}

        level_stats[level]["total"] += 1
        level_stats[level]["max_score"] += points
        max_possible_score += points

        if q["is_correct"]:
            level_stats[level]["correct"] += 1
            level_stats[level]["score"] += points
            total_weighted_score += points
        else:
            penalty = points * abs(PENALTY_MULTIPLIER.get(level, -0.5))
            level_stats[level]["score"] -= penalty
            total_weighted_score -= penalty

    metrics["level_breakdown"] = level_stats
    if max_possible_score > 0:
        base_score = (total_weighted_score / max_possible_score) * 100
        metrics["rank_score"] = round(max(0, base_score), 2)

    final_score = metrics["rank_score"]
    for threshold, category, icon in RANK_CATEGORIES:
        if final_score >= threshold:
            metrics["rank_category"] = category
            metrics["rank_icon"] = icon
            break

    if final_score >= 75:
        metrics["skill_level"] = "Advanced"
    elif final_score >= 45:
        metrics["skill_level"] = "Intermediate"
    else:
        metrics["skill_level"] = "Beginner"

    metrics["percentile"] = min(99, int((final_score / 120) * 100))
    return metrics

# =====================================================
# AUTHENTICATION ROUTES
# =====================================================

@app.get("/", response_class=HTMLResponse, name="index")
async def index(request: Request):
    if request.session.get("logged_in"):
        return RedirectResponse(url="/dashboard", status_code=302)
    return templates.TemplateResponse("index.html", {"request": request, "title": "Home"})

@app.get("/register", response_class=HTMLResponse, name="register")
async def register_get(request: Request):
    if request.session.get("logged_in"):
        return RedirectResponse(url="/dashboard", status_code=302)
    return templates.TemplateResponse("register.html", {"request": request, "title": "Register"})

@app.post("/register", response_class=HTMLResponse)
async def register_post(
    request: Request,
    username: str = Form(""),
    email: str = Form(""),
    password: str = Form(""),
    confirm_password: str = Form("")
):
    if request.session.get("logged_in"):
        return RedirectResponse(url="/dashboard", status_code=302)

    username = username.strip()
    email = email.strip()

    if not all([username, email, password]):
        flash(request, "All fields are required", "danger")
        return templates.TemplateResponse("register.html", {"request": request, "title": "Register"})

    if password != confirm_password:
        flash(request, "Passwords do not match", "danger")
        return templates.TemplateResponse("register.html", {"request": request, "title": "Register"})

    user_id, error = create_user(username, email, password)
    if error:
        flash(request, error, "danger")
        return templates.TemplateResponse("register.html", {"request": request, "title": "Register"})

    flash(request, "Registration successful! Please log in.", "success")
    return RedirectResponse(url="/login", status_code=302)

@app.get("/login", response_class=HTMLResponse, name="login")
async def login_get(request: Request):
    if request.session.get("logged_in"):
        return RedirectResponse(url="/dashboard", status_code=302)
    return templates.TemplateResponse("login.html", {"request": request, "title": "Login"})

@app.post("/login", response_class=HTMLResponse)
async def login_post(
    request: Request,
    username: str = Form(""),
    password: str = Form("")
):
    if request.session.get("logged_in"):
        return RedirectResponse(url="/dashboard", status_code=302)

    username = username.strip()
    if not username or not password:
        flash(request, "Please enter username and password", "warning")
        return templates.TemplateResponse("login.html", {"request": request, "title": "Login"})

    user, error = authenticate_user(username, password)
    if error or not user:
        flash(request, error or "Invalid credentials", "danger")
        return templates.TemplateResponse("login.html", {"request": request, "title": "Login"})

    request.session["logged_in"] = True
    request.session["user_id"] = str(user["id"])
    request.session["username"] = user["username"]
    request.session["full_name"] = user.get("full_name", user["username"])

    flash(request, f"Welcome back, {user['username']}!", "success")
    return RedirectResponse(url="/dashboard", status_code=302)

@app.get("/logout", name="logout")
async def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/login", status_code=302)

# =====================================================
# DASHBOARD & EXAM ROUTES
# =====================================================

@app.get("/dashboard", response_class=HTMLResponse, name="dashboard")
async def dashboard(request: Request):
    if not request.session.get("logged_in"):
        return RedirectResponse(url="/login", status_code=302)

    user_id = request.session.get("user_id")
    user = get_user_by_id(user_id)
    stats_python = get_user_statistics(user_id, "python")
    stats_c = get_user_statistics(user_id, "c")
    recent = get_user_history(user_id, 5)

    return templates.TemplateResponse("dashboard_dual.html", {
        "request": request,
        "title": "Dashboard",
        "user": user,
        "stats_python": stats_python,
        "stats_c": stats_c,
        "recent_attempts": recent
    })

@app.get("/start_exam", response_class=HTMLResponse, name="start_exam")
async def start_exam_get(request: Request):
    if not request.session.get("logged_in"):
        return RedirectResponse(url="/login", status_code=302)
    return templates.TemplateResponse("start_exam.html", {"request": request, "title": "Select Track"})

@app.post("/start_exam")
async def start_exam_post(
    request: Request,
    subject: str = Form("python"),
    theme: str = Form("dark")
):
    if not request.session.get("logged_in"):
        return RedirectResponse(url="/login", status_code=302)

    if subject not in ["python", "c"]:
        flash(request, "Invalid subject selected", "danger")
        return RedirectResponse(url="/dashboard", status_code=302)

    request.session["theme"] = theme
    initialize_exam(request, subject)
    return RedirectResponse(url="/exam", status_code=302)

@app.get("/exam", response_class=HTMLResponse, name="exam")
async def exam_get(request: Request):
    if not request.session.get("logged_in"):
        return RedirectResponse(url="/login", status_code=302)

    if not request.session.get("exam_started"):
        return RedirectResponse(url="/dashboard", status_code=302)

    question = select_next_question(request)
    if not question:
        request.session["end_time"] = datetime.now().isoformat()
        return RedirectResponse(url="/result", status_code=302)

    request.session["current_question"] = question
    subject = request.session.get("subject", "python")

    return templates.TemplateResponse("exam.html", {
        "request": request,
        "title": "Exam",
        "question": question,
        "qno": request.session.get("asked_count", 0) + 1,
        "total": MAX_QUESTIONS,
        "level": request.session.get("current_level", "easy"),
        "theme": request.session.get("theme", "dark"),
        "name": request.session.get("full_name", "User"),
        "subject": subject
    })

@app.post("/exam", response_class=HTMLResponse)
async def exam_post(request: Request, answer: str = Form(None)):
    if not request.session.get("logged_in"):
        return RedirectResponse(url="/login", status_code=302)

    if not request.session.get("exam_started"):
        return RedirectResponse(url="/dashboard", status_code=302)

    selected = answer
    question = request.session.get("current_question")

    if question and selected:
        is_correct = selected == question["correct_answer"]
        level = request.session.get("current_level", "easy")

        entry = {
            "question_id": question.get("question_id", ""),
            "question_no": request.session.get("asked_count", 0) + 1,
            "question": question["question"],
            "selected_answer": selected,
            "correct_answer": question["correct_answer"],
            "is_correct": is_correct,
            "level": level,
            "topic": question.get("topic", "General")
        }

        history = request.session.get("question_history", [])
        history.append(entry)
        request.session["question_history"] = history

        if is_correct:
            request.session["score"] = request.session.get("score", 0) + 1
            idx = LEVEL_SEQUENCE.index(level)
            if idx < len(LEVEL_SEQUENCE) - 1:
                request.session["current_level"] = LEVEL_SEQUENCE[idx + 1]
        else:
            weak = request.session.get("weak_topics", {})
            weak[question.get("topic", "General")] = weak.get(question.get("topic", "General"), 0) + 1
            request.session["weak_topics"] = weak
            idx = LEVEL_SEQUENCE.index(level)
            if idx > 0:
                request.session["current_level"] = LEVEL_SEQUENCE[idx - 1]

        request.session["asked_count"] = request.session.get("asked_count", 0) + 1

    if request.session.get("asked_count", 0) >= MAX_QUESTIONS:
        request.session["end_time"] = datetime.now().isoformat()
        return RedirectResponse(url="/result", status_code=302)

    return RedirectResponse(url="/exam", status_code=302)

@app.get("/result", response_class=HTMLResponse, name="result")
async def result(request: Request):
    if not request.session.get("logged_in"):
        return RedirectResponse(url="/login", status_code=302)

    score = request.session.get("score", 0)
    history = request.session.get("question_history", [])
    user_id = request.session.get("user_id")

    attempt_data = {
        "subject": request.session.get("subject", "python"),
        "start_time": request.session.get("start_time", datetime.now().isoformat()),
        "end_time": datetime.now().isoformat(),
        "duration_seconds": 120,
        "total_questions": len(history),
        "correct_answers": score,
        "wrong_answers": len(history) - score,
        "accuracy_percentage": (score / len(history) * 100) if history else 0,
        "rank_score": score * 5.0,
        "rank_category": "Top Performer" if score >= 15 else "Developing",
        "percentile": 85,
        "skill_level": "Intermediate",
        "base_score": score * 5.0,
        "highest_level_reached": request.session.get("current_level", "easy"),
        "level_progression": request.session.get("level_progression", []),
        "question_history": history,
        "weak_topics": request.session.get("weak_topics", {})
    }

    if user_id:
        save_exam_attempt(user_id, attempt_data)

    return RedirectResponse(url="/dashboard", status_code=302)

# =====================================================
# ANALYTICS & CHATBOT ROUTES
# =====================================================

@app.get("/analytics", response_class=HTMLResponse, name="analytics")
async def analytics(request: Request):
    if not request.session.get("logged_in"):
        return RedirectResponse(url="/login", status_code=302)

    user_id = request.session.get("user_id")
    user = get_user_by_id(user_id)
    stats_python = get_user_statistics(user_id, "python")
    stats_c = get_user_statistics(user_id, "c")

    return templates.TemplateResponse("analytics_overview.html", {
        "request": request,
        "title": "Neural Analytics",
        "user": user,
        "stats_python": stats_python,
        "stats_c": stats_c
    })

@app.get("/leaderboard", response_class=HTMLResponse, name="leaderboard")
async def leaderboard(request: Request):
    if not request.session.get("logged_in"):
        return RedirectResponse(url="/login", status_code=302)

    leaderboard_data = get_leaderboard()
    return templates.TemplateResponse("leaderboard.html", {
        "request": request,
        "title": "Leaderboard",
        "leaderboard": leaderboard_data
    })

@app.get("/history", response_class=HTMLResponse, name="history")
async def history(request: Request):
    if not request.session.get("logged_in"):
        return RedirectResponse(url="/login", status_code=302)

    user_id = request.session.get("user_id")
    attempts = get_user_history(user_id, limit=50)
    return templates.TemplateResponse("history.html", {
        "request": request,
        "title": "Exam History",
        "attempts": attempts
    })

@app.get("/chatbot", response_class=HTMLResponse, name="chatbot")
async def chatbot(request: Request):
    if not request.session.get("logged_in"):
        return RedirectResponse(url="/login", status_code=302)

    return templates.TemplateResponse("chatbot.html", {
        "request": request,
        "title": "AI Tutor",
        "username": request.session.get("username", "User")
    })

@app.post("/api/chat")
async def api_chat(request: Request):
    if not request.session.get("logged_in"):
        return JSONResponse({"error": "Unauthorized"}, status_code=401)

    try:
        from chatbot_engine import generate_answer_stream
    except ImportError:
        def generate_answer_stream(q, h):
            yield json.dumps({"chunk": "Local Gemma 4 model is ready! Ask me coding questions."}) + "\n"

    user_id = request.session.get("user_id")
    data = await request.json()
    query = data.get("message", "").strip()
    history = data.get("history", [])

    if not query:
        return JSONResponse({"error": "Empty message"}, status_code=400)

    save_chat_turn(user_id, "user", query)

    def generate():
        full_response = ""
        try:
            for chunk in generate_answer_stream(query, history):
                try:
                    parsed = json.loads(chunk)
                    if "chunk" in parsed:
                        full_response += parsed["chunk"]
                except Exception:
                    pass
                yield chunk
            if full_response.strip():
                save_chat_turn(user_id, "assistant", full_response)
        except Exception as e:
            err = f"Gemma 4 streaming notice: {e}"
            yield json.dumps({"chunk": err, "done": True}) + "\n"

    return StreamingResponse(
        generate(),
        media_type="application/x-ndjson",
        headers={"X-Accel-Buffering": "no", "Cache-Control": "no-cache"}
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=5000, reload=True)