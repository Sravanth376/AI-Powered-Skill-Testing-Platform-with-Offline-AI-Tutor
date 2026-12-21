# chatbot_engine.py  --  Smart Query Router  (auto-generated)
import os, json, pickle, threading, time, numpy as np, re

BASE_DIR  = os.path.dirname(os.path.abspath(__file__))
DATA_DIR  = os.path.join(BASE_DIR,  "chatbot_data")
MODEL_DIR = os.path.join(DATA_DIR,  "models")
INDEX_DIR = os.path.join(DATA_DIR,  "rag_index")
MODEL_FILE = "ai_tutor.gguf"

_llm = _embedder = _faiss_index = _documents = None
_lock = threading.Lock()
_initialized = False

# ── Token budget per category (lower = faster + shorter) ────
TOKEN_BUDGET = {
    "LOOKUP":  0,    # RAG only, no LLM
    "CHAT":    80,   # 1-2 sentence reply
    "EXPLAIN": 150,  # clear explanation with example
    "CODE":    300,  # complete working program
}

# ── Query Router  (no AI needed, pure keyword match, <1ms) ──────
_LOOKUP_PATS = [
    r"^what is ", r"^what are ", r"^define ", r"^meaning of ",
    r"^tell me about ", r"^what does .* mean", r"^difference between",
    r"^types of ", r"^features of ", r"^advantages of ", r"^disadvantages of",
    r"^list ", r"^examples of ",
]
_EXPLAIN_PATS = [
    r"explain", r"how does", r"how do", r"why is", r"why does",
    r"describe", r"show me how", r"understand", r"concept of",
    r"what is the use of", r"purpose of",
]
_CODE_PATS = [
    r"write a?", r"write me", r"code for", r"program (for|to|that)",
    r"implement", r"create a?", r"make a?", r"build a?",
    r"give me code", r"give me a program", r"generate code",
    r"function (for|to|that)", r"algorithm for", r"how to code",
    r"sort", r"search", r"linkedlist", r"fibonacci", r"factorial",
    r"binary tree", r"stack", r"queue", r"recursion.*example",
]

def classify_query(q):
    q_l = q.lower().strip()
    for p in _CODE_PATS:
        if re.search(p, q_l): return 'CODE'
    for p in _LOOKUP_PATS:
        if re.search(p, q_l): return 'LOOKUP'
    for p in _EXPLAIN_PATS:
        if re.search(p, q_l): return 'EXPLAIN'
    return 'CHAT'

def detect_language(q):
    q = q.lower()
    if any(w in q for w in ["c++","cpp","c plus"]): return "C++"
    if any(w in q for w in [" java ","java.","in java","java program","write java","java class"]): return "Java"
    if any(w in q for w in ["python ","python.","in python","python program","write python","def "]): return "Python"
    if any(w in q for w in [" c "," c.","c program","in c ","write c ","c language","#include"]): return "C"
    return "General"

def _get_embedder():
    global _embedder
    if _embedder is None:
        from sentence_transformers import SentenceTransformer
        _embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2",
            cache_folder=os.path.join(DATA_DIR, "st_cache"))
    return _embedder

def _build_rag_index():
    import faiss
    from chatbot_knowledge_base import get_all_documents
    ip = os.path.join(INDEX_DIR, "faiss.index")
    dp = os.path.join(INDEX_DIR, "documents.pkl")
    if os.path.exists(ip) and os.path.exists(dp):
        print("Loading RAG index...")
        idx = faiss.read_index(ip)
        with open(dp, "rb") as f: docs = pickle.load(f)
        print(f"  {len(docs)} docs ready.")
        return idx, docs
    print("Building RAG index (first run)...")
    os.makedirs(INDEX_DIR, exist_ok=True)
    docs  = get_all_documents()
    emb   = _get_embedder()
    texts = [d["topic"] + "\n" + d["content"] for d in docs]
    vecs  = emb.encode(texts, show_progress_bar=True, batch_size=16)
    vecs  = np.array(vecs, dtype=np.float32)
    idx   = faiss.IndexFlatIP(vecs.shape[1])
    faiss.normalize_L2(vecs)
    idx.add(vecs)
    faiss.write_index(idx, ip)
    with open(dp, "wb") as f: pickle.dump(docs, f)
    print(f"  RAG built: {len(docs)} docs.")
    return idx, docs

def _retrieve(query, top_k=1):
    global _faiss_index, _documents
    if _faiss_index is None: return "", 0.0
    try:
        import faiss
        q = np.array(_get_embedder().encode([query], show_progress_bar=False), dtype=np.float32)
        faiss.normalize_L2(q)
        scores, ids = _faiss_index.search(q, top_k)
        best_score = float(scores[0][0]) if ids[0][0] >= 0 else 0.0
        out = []
        for i, s in zip(ids[0], scores[0]):
            if i >= 0 and s > 0.30:
                # Only take first 200 chars — keeps responses short
                out.append(_documents[i]["content"][:200])
        return "\n".join(out), best_score
    except Exception as e:
        print(f"RAG err: {e}"); return "", 0.0

def _load_llm():
    global _llm
    mp = os.path.join(MODEL_DIR, MODEL_FILE)
    if not os.path.exists(mp):
        print(f"Model missing: {mp}"); print("  Run: python setup_chatbot.py"); return False
    try:
        from ctransformers import AutoModelForCausalLM
        import multiprocessing
        # Using physical cores (half of logical processors) is consistently faster for GGML model inference on CPUs
        t = max(1, multiprocessing.cpu_count() // 2)
        print(f"Loading DeepSeek Coder 1.3B AI Tutor ({t} physical threads)...")
        _llm = AutoModelForCausalLM.from_pretrained(
            mp,
            model_type="llama",        # DeepSeek uses Llama architecture
            local_files_only=True,
            threads=t,
            batch_size=512,            
            context_length=1024,       # Kept at 1024 for speed
            max_new_tokens=250,        
            temperature=0.7,
            top_p=0.9,
            top_k=20,
            repetition_penalty=1.1)
        print("  AI Tutor (DeepSeek) ready!"); return True
    except Exception as e:
        print(f"LLM error: {e}"); return False

def initialize():
    global _faiss_index, _documents, _initialized
    with _lock:
        if _initialized: return True
        os.makedirs(DATA_DIR, exist_ok=True)
        os.makedirs(MODEL_DIR, exist_ok=True)
        os.makedirs(INDEX_DIR, exist_ok=True)
        try: _faiss_index, _documents = _build_rag_index()
        except Exception as e: print(f"RAG init err: {e}")
        ok = _load_llm()
        _initialized = True
        return ok

def is_model_loaded(): return _llm is not None

def _make_prompt(query, context, category, history=None):
    lang = detect_language(query)
    
    # DeepSeek Instruct format baseline
    if category == 'CODE':
        instruction = f"You are an expert coding tutor. Write a complete, working {lang} program. Add comments explaining each step. Use ``` code blocks."
    elif category == 'EXPLAIN':
        instruction = "You are a patient programming teacher explaining to a student. Explain in simple words with a short example. Use 2-3 sentences max. If code helps, show a tiny example in ``` blocks."
    else:
        instruction = "You are a helpful tutor. Answer clearly and simply in 1-2 sentences."

    prompt = f"### Instruction:\n{instruction}\n"
    
    if context.strip():
        prompt += f"\nContext information to help you answer:\n{context[:300]}\n"
        
    if history and len(history) > 0:
        prompt += "\nChat History:\n"
        for msg in history[-3:]:
            role_name = "User" if msg.get('role') == 'user' else "Assistant"
            prompt += f"{role_name}: {msg.get('content')}\n"
            
    prompt += f"\nUser: {query}\n\n### Response:\n"
    return prompt

def _dispatch(query, history=None):
    """Returns (category, context, rag_score) for a query."""
    category = classify_query(query)
    context, rag_score = _retrieve(query)
    # If RAG is very confident, treat as LOOKUP regardless of category
    if rag_score > 0.72 and category != 'CODE':
        category = 'LOOKUP'
    return category, context, rag_score

def generate_answer_stream(query, history=None):
    lang = detect_language(query)
    category, context, rag_score = _dispatch(query, history)
    t0 = time.time()

    # ── Tier 1: LOOKUP  (instant, no LLM) ───────────────────────
    if category == 'LOOKUP' or (rag_score > 0.72 and _llm is None):
        if context.strip():
            # Extract just the first 2 sentences for a clean short answer
            sentences = [s.strip() for s in context.replace('\n',' ').split('.') if s.strip()]
            short = '. '.join(sentences[:2]) + '.'
            yield json.dumps({"chunk": short, "done": False, "language": lang, "category": "LOOKUP"}) + "\n"
            yield json.dumps({"chunk": "", "done": True, "language": lang, "category": "LOOKUP"}) + "\n"
            return

    # ── Tier 2/3/4: LLM path ────────────────────────────────────
    if _llm is None:
        msg = context.strip() if context.strip() else 'Model not loaded. Run `python setup_chatbot.py`.'
        yield json.dumps({"chunk": msg, "done": False, "language": lang, "category": category}) + "\n"
        yield json.dumps({"chunk": "", "done": True, "language": lang, "category": category}) + "\n"
        return

    # Set token budget based on category
    max_tok = TOKEN_BUDGET.get(category, 150)
    prompt  = _make_prompt(query, context, category, history)
    cat_label = {"CODE":"Code","EXPLAIN":"Explanation","CHAT":"Answer"}.get(category, "Answer")
    header = f"[{cat_label} — generating...]\n\n"
    yield json.dumps({"chunk": header, "done": False, "language": lang, "category": category}) + "\n"
    try:
        for token in _llm(prompt, max_new_tokens=max_tok, stream=True):
            if token:
                yield json.dumps({"chunk": token, "done": False, "language": lang, "category": category}) + "\n"
    except Exception as e:
        yield json.dumps({"chunk": str(e), "done": False, "language": lang, "category": category}) + "\n"
    yield json.dumps({"chunk": "", "done": True, "language": lang, "category": category}) + "\n"

# Keep this so app.py doesn't break
def generate_answer(query, history=None):
    parts = []
    for chunk_json in generate_answer_stream(query, history):
        try:
            d = json.loads(chunk_json)
            if d.get('chunk'): parts.append(d['chunk'])
            if d.get('done') and parts:
                return {'answer': ''.join(parts), 'language': detect_language(query)}
        except: pass
    return {'answer': ''.join(parts), 'language': detect_language(query)}
