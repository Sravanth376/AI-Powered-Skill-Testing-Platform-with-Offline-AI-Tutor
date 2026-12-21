"""
Database module with PostgreSQL support and automatic SQLite fallback.
Handles users, exam attempts, chat history, and response cache.
"""

import os
import json
import uuid
import sqlite3
import psycopg2
import psycopg2.extras
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:password@localhost:5432/skill_platform"
)

_USE_SQLITE = False
_SQLITE_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "db", "platform.db"
)


class SqliteDictCursor:
    def __init__(self, conn):
        self.conn = conn
        self.cur = conn.cursor()

    def execute(self, sql, params=()):
        sql_converted = sql.replace("%s", "?")
        sql_converted = sql_converted.replace("gen_random_uuid()", "lower(hex(randomblob(16)))")
        sql_converted = sql_converted.replace("TIMESTAMPTZ DEFAULT NOW()", "TEXT DEFAULT CURRENT_TIMESTAMP")
        sql_converted = sql_converted.replace("TIMESTAMPTZ", "TEXT")
        sql_converted = sql_converted.replace("NOW()", "CURRENT_TIMESTAMP")
        sql_converted = sql_converted.replace("CREATE EXTENSION IF NOT EXISTS pgcrypto;", "")
        if not sql_converted.strip():
            return
        return self.cur.execute(sql_converted, params)

    def fetchone(self):
        row = self.cur.fetchone()
        return dict(row) if row else None

    def fetchall(self):
        rows = self.cur.fetchall()
        return [dict(r) for r in rows]

    def close(self):
        self.cur.close()


class SqliteConnectionWrapper:
    def __init__(self, db_path):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.autocommit = False

    def cursor(self, cursor_factory=None):
        return SqliteDictCursor(self.conn)

    def commit(self):
        self.conn.commit()

    def rollback(self):
        self.conn.rollback()

    def close(self):
        self.conn.close()


def get_db():
    """Return PostgreSQL connection or fallback to SQLite connection."""
    global _USE_SQLITE
    if _USE_SQLITE:
        return SqliteConnectionWrapper(_SQLITE_PATH)

    try:
        conn = psycopg2.connect(DATABASE_URL)
        conn.autocommit = False
        return conn
    except Exception as e:
        if not _USE_SQLITE:
            print(f"[NOTE] PostgreSQL not reachable ({e}). Running on SQLite (db/platform.db)")
            _USE_SQLITE = True
        return SqliteConnectionWrapper(_SQLITE_PATH)


def _dict_cursor(conn):
    """Return a dictionary cursor for the connection."""
    if isinstance(conn, SqliteConnectionWrapper):
        return conn.cursor()
    return conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)


def init_database():
    """Create all database tables."""
    global _USE_SQLITE
    try:
        conn = get_db()
        cur = _dict_cursor(conn)

        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id            TEXT PRIMARY KEY,
                username      TEXT UNIQUE NOT NULL,
                email         TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                full_name     TEXT NOT NULL,
                created_at    TEXT DEFAULT CURRENT_TIMESTAMP,
                last_login    TEXT,
                is_active     INTEGER DEFAULT 1
            );
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS exam_attempts (
                id                    TEXT PRIMARY KEY,
                user_id               TEXT NOT NULL,
                subject               TEXT NOT NULL DEFAULT 'python',
                start_time            TEXT NOT NULL,
                end_time              TEXT NOT NULL,
                duration_seconds      INTEGER NOT NULL,
                total_questions       INTEGER DEFAULT 20,
                correct_answers       INTEGER NOT NULL,
                wrong_answers         INTEGER NOT NULL,
                accuracy_percentage   REAL NOT NULL,
                rank_score            REAL NOT NULL,
                rank_category         TEXT NOT NULL,
                percentile            INTEGER NOT NULL,
                skill_level           TEXT NOT NULL,
                base_score            REAL NOT NULL,
                consistency_bonus     REAL DEFAULT 0.0,
                progression_bonus     REAL DEFAULT 0.0,
                time_efficiency_bonus REAL DEFAULT 0.0,
                highest_level_reached TEXT NOT NULL,
                level_progression     TEXT,
                question_history      TEXT NOT NULL,
                weak_topics           TEXT,
                level_stats           TEXT,
                theme                 TEXT DEFAULT 'light',
                created_at            TEXT DEFAULT CURRENT_TIMESTAMP
            );
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id         TEXT PRIMARY KEY,
                user_id    TEXT NOT NULL,
                role       TEXT NOT NULL,
                content    TEXT NOT NULL,
                language   TEXT DEFAULT 'General',
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS response_cache (
                id         TEXT PRIMARY KEY,
                question   TEXT NOT NULL,
                embedding  TEXT NOT NULL,
                answer     TEXT NOT NULL,
                language   TEXT DEFAULT 'General',
                category   TEXT DEFAULT 'CHAT',
                hit_count  INTEGER DEFAULT 1,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                last_used  TEXT DEFAULT CURRENT_TIMESTAMP
            );
        """)

        conn.commit()
        conn.close()
        db_type = "SQLite (db/platform.db)" if _USE_SQLITE else "PostgreSQL"
        print(f"[OK] Database initialized successfully using {db_type}!")
    except Exception as e:
        print(f"[ERROR] Database init error: {e}")

# Ensure tables exist
init_database()

# =====================================================
# USER FUNCTIONS
# =====================================================

def create_user(username: str, email: str, password: str):
    if len(password) < 6:
        return None, "Password must be at least 6 characters"

    conn = get_db()
    cur = _dict_cursor(conn)

    try:
        cur.execute("SELECT id FROM users WHERE username = %s", (username,))
        if cur.fetchone():
            conn.close()
            return None, "Username already exists"

        cur.execute("SELECT id FROM users WHERE email = %s", (email,))
        if cur.fetchone():
            conn.close()
            return None, "Email already registered"

        user_id = str(uuid.uuid4())
        password_hash = generate_password_hash(password)
        now = datetime.utcnow().isoformat()

        cur.execute(
            "INSERT INTO users (id, username, email, password_hash, full_name, created_at) VALUES (%s, %s, %s, %s, %s, %s)",
            (user_id, username, email, password_hash, username, now)
        )
        conn.commit()
        conn.close()
        return user_id, None
    except Exception as e:
        try:
            conn.rollback()
            conn.close()
        except Exception:
            pass
        return None, f"Database error: {e}"


def authenticate_user(username: str, password: str):
    try:
        conn = get_db()
        cur = _dict_cursor(conn)
        cur.execute("SELECT * FROM users WHERE username = %s LIMIT 1", (username,))
        user = cur.fetchone()

        if not user:
            conn.close()
            return None, "Invalid username or password"

        user_dict = dict(user)
        if not check_password_hash(user_dict["password_hash"], password):
            conn.close()
            return None, "Invalid username or password"

        now = datetime.utcnow().isoformat()
        cur.execute("UPDATE users SET last_login = %s WHERE id = %s", (now, user_dict["id"]))
        conn.commit()
        conn.close()
        return user_dict, None
    except Exception as e:
        return None, f"Database error: {e}"


def get_user_by_id(user_id: str):
    try:
        conn = get_db()
        cur = _dict_cursor(conn)
        cur.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        row = cur.fetchone()
        conn.close()
        return dict(row) if row else None
    except Exception:
        return None

# =====================================================
# EXAM ATTEMPT FUNCTIONS
# =====================================================

def save_exam_attempt(user_id: str, attempt_data: dict):
    try:
        conn = get_db()
        cur = _dict_cursor(conn)
        attempt_id = str(uuid.uuid4())

        cur.execute("""
            INSERT INTO exam_attempts (
                id, user_id, subject, start_time, end_time, duration_seconds,
                total_questions, correct_answers, wrong_answers, accuracy_percentage,
                rank_score, rank_category, percentile, skill_level, base_score,
                consistency_bonus, progression_bonus, time_efficiency_bonus,
                highest_level_reached, level_progression, question_history,
                weak_topics, level_stats, theme, created_at
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            attempt_id,
            user_id,
            attempt_data.get("subject", "python"),
            attempt_data.get("start_time", ""),
            attempt_data.get("end_time", ""),
            attempt_data.get("duration_seconds", 0),
            attempt_data.get("total_questions", 20),
            attempt_data.get("correct_answers", 0),
            attempt_data.get("wrong_answers", 0),
            attempt_data.get("accuracy_percentage", 0.0),
            attempt_data.get("rank_score", 0.0),
            attempt_data.get("rank_category", "Beginner"),
            attempt_data.get("percentile", 0),
            attempt_data.get("skill_level", "Beginner"),
            attempt_data.get("base_score", 0.0),
            attempt_data.get("consistency_bonus", 0.0),
            attempt_data.get("progression_bonus", 0.0),
            attempt_data.get("time_efficiency_bonus", 0.0),
            attempt_data.get("highest_level_reached", "easy"),
            json.dumps(attempt_data.get("level_progression", [])),
            json.dumps(attempt_data.get("question_history", [])),
            json.dumps(attempt_data.get("weak_topics", {})),
            json.dumps(attempt_data.get("level_stats", {})),
            attempt_data.get("theme", "light"),
            datetime.utcnow().isoformat()
        ))

        conn.commit()
        conn.close()
        return attempt_id
    except Exception as e:
        print(f"Error saving attempt: {e}")
        return str(uuid.uuid4())


def get_user_history(user_id: str, limit: int = 20, subject: str = None):
    try:
        conn = get_db()
        cur = _dict_cursor(conn)
        if subject:
            cur.execute(
                "SELECT * FROM exam_attempts WHERE user_id = %s AND subject = %s ORDER BY created_at DESC LIMIT %s",
                (user_id, subject, limit)
            )
        else:
            cur.execute(
                "SELECT * FROM exam_attempts WHERE user_id = %s ORDER BY created_at DESC LIMIT %s",
                (user_id, limit)
            )
        rows = cur.fetchall()
        conn.close()
        return [dict(r) for r in rows] if rows else []
    except Exception:
        return []


def get_user_statistics(user_id: str, subject: str = "python"):
    history = get_user_history(user_id, limit=100, subject=subject)
    if not history:
        return {
            "total_attempts": 0,
            "average_score": 0.0,
            "best_score": 0.0,
            "highest_rank": "None",
            "last_attempt": None
        }

    scores = [h["rank_score"] for h in history]
    return {
        "total_attempts": len(history),
        "average_score": sum(scores) / len(scores),
        "best_score": max(scores),
        "highest_rank": history[0].get("rank_category", "Beginner"),
        "last_attempt": history[0]
    }


def get_attempt_by_id(attempt_id: str):
    try:
        conn = get_db()
        cur = _dict_cursor(conn)
        cur.execute("SELECT * FROM exam_attempts WHERE id = %s", (attempt_id,))
        row = cur.fetchone()
        conn.close()
        return dict(row) if row else None
    except Exception:
        return None


def get_leaderboard(subject: str = None, limit: int = 50):
    try:
        conn = get_db()
        cur = _dict_cursor(conn)
        if subject:
            cur.execute("""
                SELECT u.username, u.full_name, e.subject, MAX(e.rank_score) as best_score,
                       e.rank_category, e.skill_level, COUNT(e.id) as attempts_count
                FROM exam_attempts e
                JOIN users u ON e.user_id = u.id
                WHERE e.subject = %s
                GROUP BY u.id, u.username, u.full_name, e.subject, e.rank_category, e.skill_level
                ORDER BY best_score DESC LIMIT %s
            """, (subject, limit))
        else:
            cur.execute("""
                SELECT u.username, u.full_name, e.subject, MAX(e.rank_score) as best_score,
                       e.rank_category, e.skill_level, COUNT(e.id) as attempts_count
                FROM exam_attempts e
                JOIN users u ON e.user_id = u.id
                GROUP BY u.id, u.username, u.full_name, e.subject, e.rank_category, e.skill_level
                ORDER BY best_score DESC LIMIT %s
            """, (limit,))
        rows = cur.fetchall()
        conn.close()
        return [dict(r) for r in rows] if rows else []
    except Exception:
        return []


def get_user_rank(user_id: str, subject: str = None):
    leaderboard = get_leaderboard(subject=subject, limit=500)
    user = get_user_by_id(user_id)
    if not user:
        return 0
    for idx, entry in enumerate(leaderboard):
        if entry.get("username") == user.get("username"):
            return idx + 1
    return len(leaderboard) + 1

# =====================================================
# CHAT FUNCTIONS
# =====================================================

def save_chat_turn(user_id: str, role: str, content: str, language: str = "General"):
    try:
        conn = get_db()
        cur = _dict_cursor(conn)
        chat_id = str(uuid.uuid4())
        cur.execute(
            "INSERT INTO chat_history (id, user_id, role, content, language, created_at) VALUES (%s, %s, %s, %s, %s, %s)",
            (chat_id, user_id, role, content, language, datetime.utcnow().isoformat())
        )
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Error saving chat turn: {e}")


def get_chat_history(user_id: str, limit: int = 20):
    try:
        conn = get_db()
        cur = _dict_cursor(conn)
        cur.execute(
            "SELECT * FROM chat_history WHERE user_id = %s ORDER BY created_at ASC LIMIT %s",
            (user_id, limit)
        )
        rows = cur.fetchall()
        conn.close()
        return [dict(r) for r in rows] if rows else []
    except Exception:
        return []