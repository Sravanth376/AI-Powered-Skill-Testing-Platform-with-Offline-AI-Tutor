# 🔧 COMPLETE FIX GUIDE

## ❌ Error: 'stats' is undefined

**Cause:** Missing `dashboard_dual.html` template

**Solution:** Add the `dashboard_dual.html` file to your `templates/` folder

---

## ✅ COMPLETE FILE CHECKLIST

### Required Files in Project Root:
- [ ] `app_fixed.py` (rename to `app.py`)
- [ ] `models_standalone.py`
- [ ] `adaptive_exam_dual.py`
- [ ] `python_mcq_dataset.csv` (your existing file)
- [ ] `c_mcq_dataset.csv` (NEW)

### Required Files in templates/ folder:
- [ ] `register.html`
- [ ] `login.html`
- [ ] `dashboard_dual.html` ⭐ **THIS WAS MISSING!**
- [ ] `history.html` ⭐ **NEW**
- [ ] `exam.html` (your existing file)
- [ ] `result.html` (your existing file)

---

## 🚀 STEP-BY-STEP INSTALLATION

### Step 1: Install Werkzeug ONLY
```bash
pip install Werkzeug
```

### Step 2: Organize Your Files

```
your_project/
├── app.py (renamed from app_fixed.py)
├── models_standalone.py
├── adaptive_exam_dual.py
├── python_mcq_dataset.csv
├── c_mcq_dataset.csv
└── templates/
    ├── register.html
    ├── login.html
    ├── dashboard_dual.html  ← MUST HAVE!
    ├── history.html
    ├── exam.html
    └── result.html
```

### Step 3: Run
```bash
python app.py
```

You should see:
```
✅ Database initialized successfully!
✅ Loaded PYTHON questions successfully!
✅ Loaded C questions successfully!

🚀 Starting Adaptive Exam Platform...
📊 Python & C Programming Available
🌐 Open: http://localhost:5000
```

---

## 🐛 Common Errors & Fixes

### Error 1: "jinja2.exceptions.UndefinedError: 'stats' is undefined"

**Cause:** Missing `dashboard_dual.html` or using wrong template name

**Fix:**
1. Make sure `dashboard_dual.html` exists in `templates/` folder
2. Check that app.py has: `return render_template("dashboard_dual.html", ...)`

### Error 2: "ModuleNotFoundError: No module named 'flask_sqlalchemy'"

**Cause:** Using old app.py instead of app_fixed.py

**Fix:**
1. Delete old app.py
2. Rename `app_fixed.py` to `app.py`
3. Use `models_standalone.py` (NOT models.py)

### Error 3: "FileNotFoundError: python_mcq_dataset.csv"

**Cause:** CSV files not in project root

**Fix:**
1. Make sure CSV files are in same folder as app.py
2. NOT in templates/ folder
3. NOT in a subfolder

### Error 4: "TemplateNotFound: dashboard_dual.html"

**Cause:** Template file missing or in wrong location

**Fix:**
1. Create `templates/` folder if it doesn't exist
2. Put `dashboard_dual.html` inside it
3. Path should be: `your_project/templates/dashboard_dual.html`

### Error 5: Database won't create

**Fix:**
```python
# Run this in Python console:
from models_standalone import init_database
init_database()
```

### Error 6: "werkzeug.security not found"

**Fix:**
```bash
pip install Werkzeug
```

---

## 📂 Correct Folder Structure

```
your_project/
│
├── app.py                          ← Renamed from app_fixed.py
├── models_standalone.py            ← Database (NO flask-sqlalchemy)
├── adaptive_exam_dual.py           ← Question loader
│
├── python_mcq_dataset.csv          ← Your existing Python questions
├── c_mcq_dataset.csv               ← NEW: C programming questions
│
├── exam_platform.db                ← Auto-created on first run
│
└── templates/                      ← Flask templates folder
    ├── register.html               ← Registration page
    ├── login.html                  ← Login page
    ├── dashboard_dual.html         ← Dashboard with both subjects
    ├── history.html                ← Exam history
    ├── exam.html                   ← Exam questions page
    └── result.html                 ← Results page
```

---

## ✅ Verification Steps

### 1. Check Files Exist
```bash
ls -la
# Should show: app.py, models_standalone.py, adaptive_exam_dual.py

ls -la templates/
# Should show: register.html, login.html, dashboard_dual.html, history.html, exam.html, result.html

ls -la *.csv
# Should show: python_mcq_dataset.csv, c_mcq_dataset.csv
```

### 2. Test Import
```python
# Open Python console:
python

# Try importing:
from models_standalone import init_database
from adaptive_exam_dual import load_questions

# Should not error!
```

### 3. Run App
```bash
python app.py
```

Should show:
```
✅ Database initialized successfully!
✅ Loaded PYTHON questions successfully!
✅ Loaded C questions successfully!
🚀 Starting Adaptive Exam Platform...
```

### 4. Test in Browser
1. Go to: http://localhost:5000
2. Should redirect to login page
3. Click "Create Account"
4. Register successfully
5. Login
6. See dashboard with TWO subject cards:
   - 🐍 Python Programming
   - ⚙️ C Programming

---

## 🎯 Quick Fixes

### If Dashboard Shows Error:
```bash
# 1. Check template exists
ls templates/dashboard_dual.html

# 2. If missing, copy from outputs folder
cp /path/to/dashboard_dual.html templates/

# 3. Restart Flask
# Press Ctrl+C
python app.py
```

### If Questions Don't Load:
```bash
# 1. Check CSV files exist
ls *.csv

# 2. Test loading manually
python
>>> from adaptive_exam_dual import load_questions
>>> q = load_questions("python")
>>> print(len(q['easy']))  # Should show number > 0
```

### If Database Errors:
```bash
# 1. Delete old database
rm exam_platform.db

# 2. Restart app (auto-creates new DB)
python app.py
```

---

## 🆘 Still Having Issues?

### Check Python Version
```bash
python --version
# Should be Python 3.6+
```

### Check Flask Installation
```bash
pip list | grep Flask
# Should show Flask version
```

### Check All Imports
```python
# Test each import:
python -c "import flask; print('Flask OK')"
python -c "import sqlite3; print('SQLite OK')"
python -c "from werkzeug.security import generate_password_hash; print('Werkzeug OK')"
python -c "import json; print('JSON OK')"
python -c "import csv; print('CSV OK')"
```

All should print "OK"

---

## 📋 Complete Requirements

### Absolute Minimum:
```bash
pip install Flask Werkzeug
```

### Optional (already in Python):
- sqlite3 ✅ Built-in
- json ✅ Built-in
- csv ✅ Built-in
- datetime ✅ Built-in
- random ✅ Built-in

---

## 🎓 Testing Checklist

After setup, test these:

- [ ] Register new account
- [ ] Login with credentials
- [ ] See dashboard with Python & C cards
- [ ] Python stats show (0 attempts initially)
- [ ] C stats show (0 attempts initially)
- [ ] Click "Start Python Exam"
- [ ] Choose theme (light/dark)
- [ ] Answer 20 questions
- [ ] No questions repeat
- [ ] See results page
- [ ] Results saved (dashboard now shows 1 attempt)
- [ ] Click "Start C Exam"
- [ ] Different questions from Python
- [ ] Complete C exam
- [ ] Dashboard shows separate stats for each
- [ ] View history shows both attempts
- [ ] Logout works
- [ ] Login again - data persists

---

## 💡 Pro Tips

1. **Always use app_fixed.py (renamed to app.py)**
   - NOT app_with_database.py
   - NOT app_old.py

2. **Always use models_standalone.py**
   - NOT models.py

3. **Dashboard template MUST be dashboard_dual.html**
   - NOT dashboard.html

4. **CSV files must be in project root**
   - NOT in templates/
   - Same level as app.py

5. **Clear browser cache if CSS looks wrong**
   - Ctrl+Shift+R (hard refresh)
   - Or Ctrl+F5

---

## 🚀 SUCCESS!

When everything works, you'll see:

1. **No import errors** ✅
2. **Database creates automatically** ✅
3. **Both subjects load** ✅
4. **Dashboard shows two cards** ✅
5. **Exams work without repetition** ✅
6. **Results save to database** ✅
7. **History tracks both subjects** ✅

**You're ready to go!** 🎉

---

## 📞 Final Checklist

Before asking for help, verify:

- [ ] Using `app_fixed.py` (renamed to `app.py`)
- [ ] Using `models_standalone.py` (NOT models.py)
- [ ] Using `adaptive_exam_dual.py` (NOT adaptive_exam.py)
- [ ] File `dashboard_dual.html` exists in templates/
- [ ] File `history.html` exists in templates/
- [ ] Both CSV files exist in project root
- [ ] Werkzeug is installed (`pip install Werkzeug`)
- [ ] Flask is installed
- [ ] Restarted the app after changes
- [ ] Cleared browser cache

If all checked ✅ and still errors, share:
1. Exact error message
2. Screenshot of folder structure
3. First 10 lines of error traceback

Good luck! 🎓
