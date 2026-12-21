# 🗄️ DATABASE MANAGEMENT GUIDE

## How to View Database Contents

### Method 1: Quick View Script (Easiest)
```bash
python quick_view_db.py
```

Shows:
- All registered users
- Password security info
- Recent exam attempts

### Method 2: Interactive Viewer (Most Features)
```bash
python view_database.py
```

Features:
1. View all users
2. View user details by ID
3. View all exam attempts
4. View statistics
5. Search users
6. View password information

### Method 3: SQLite Browser (GUI)
```bash
# Install DB Browser for SQLite (free tool)
# Download from: https://sqlitebrowser.org/

# Then open:
exam_platform.db
```

### Method 4: Command Line
```bash
sqlite3 exam_platform.db

# Then run SQL commands:
.tables                    # Show all tables
SELECT * FROM users;       # Show all users
SELECT * FROM exam_attempts;  # Show all attempts
.quit                      # Exit
```

---

## 📊 Database Structure

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username TEXT UNIQUE,
    email TEXT UNIQUE,
    password_hash TEXT,        -- ENCRYPTED!
    full_name TEXT,
    created_at TEXT,
    last_login TEXT,
    is_active INTEGER
);
```

### Exam Attempts Table
```sql
CREATE TABLE exam_attempts (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    subject TEXT,              -- 'python' or 'c'
    start_time TEXT,
    end_time TEXT,
    duration_seconds INTEGER,
    correct_answers INTEGER,
    wrong_answers INTEGER,
    rank_score REAL,
    rank_category TEXT,
    skill_level TEXT,
    question_history TEXT,     -- JSON data
    -- ... more fields
);
```

---

## 🔒 About Passwords

### ⚠️ IMPORTANT: Passwords Cannot Be Viewed!

**Why?**
- Passwords are encrypted using PBKDF2-SHA256
- This is a one-way encryption (hash)
- Even database admins cannot see original passwords
- This is a security best practice!

**What You See:**
```
Username: johndoe
Password: pbkdf2:sha256:260000$xYz123...$abc789...
```

**What This Means:**
- The hash is 200+ characters long
- It's mathematically impossible to reverse
- Each password gets a unique "salt"
- Same password = different hash each time

**If User Forgets Password:**
1. They must create a new account, OR
2. Admin resets their password (requires code change)

---

## 📋 Common Queries

### View All Users
```sql
SELECT id, username, email, full_name, created_at 
FROM users 
ORDER BY created_at DESC;
```

### View User's Exam History
```sql
SELECT 
    subject,
    correct_answers || '/' || total_questions as score,
    rank_score,
    rank_category,
    created_at
FROM exam_attempts 
WHERE user_id = 1
ORDER BY created_at DESC;
```

### Find Top Performers
```sql
SELECT 
    u.full_name,
    MAX(ea.rank_score) as best_score,
    COUNT(ea.id) as total_attempts
FROM users u
JOIN exam_attempts ea ON u.id = ea.user_id
GROUP BY u.id
ORDER BY best_score DESC
LIMIT 10;
```

### Python vs C Statistics
```sql
SELECT 
    subject,
    COUNT(*) as attempts,
    AVG(rank_score) as avg_score,
    MAX(rank_score) as best_score
FROM exam_attempts
GROUP BY subject;
```

### Recent Activity
```sql
SELECT 
    u.username,
    ea.subject,
    ea.rank_score,
    ea.created_at
FROM exam_attempts ea
JOIN users u ON ea.user_id = u.id
ORDER BY ea.created_at DESC
LIMIT 20;
```

---

## 🛠️ Database Management Tasks

### Backup Database
```bash
# Simple copy
cp exam_platform.db exam_platform_backup_$(date +%Y%m%d).db

# Or export to SQL
sqlite3 exam_platform.db .dump > backup.sql
```

### Restore Database
```bash
# From backup file
cp exam_platform_backup_20260208.db exam_platform.db

# From SQL dump
sqlite3 exam_platform.db < backup.sql
```

### Delete Specific User
```python
import sqlite3

conn = sqlite3.connect('exam_platform.db')
cursor = conn.cursor()

# Delete user and their attempts (cascading)
user_id = 5
cursor.execute('DELETE FROM exam_attempts WHERE user_id = ?', (user_id,))
cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))

conn.commit()
conn.close()
print(f"User {user_id} deleted!")
```

### Reset User Password (Manual)
```python
from werkzeug.security import generate_password_hash
import sqlite3

conn = sqlite3.connect('exam_platform.db')
cursor = conn.cursor()

user_id = 1
new_password = "newpassword123"
password_hash = generate_password_hash(new_password)

cursor.execute('UPDATE users SET password_hash = ? WHERE id = ?', 
               (password_hash, user_id))

conn.commit()
conn.close()
print(f"Password reset for user {user_id}")
```

### Clear All Exam Attempts
```python
import sqlite3

conn = sqlite3.connect('exam_platform.db')
cursor = conn.cursor()

cursor.execute('DELETE FROM exam_attempts')
conn.commit()

print(f"Deleted {cursor.rowcount} exam attempts")
conn.close()
```

---

## 📊 View Database Contents Examples

### Example 1: View All Usernames
```python
import sqlite3

conn = sqlite3.connect('exam_platform.db')
cursor = conn.cursor()

cursor.execute('SELECT username FROM users')
usernames = cursor.fetchall()

print("Registered Usernames:")
for (username,) in usernames:
    print(f"  - {username}")

conn.close()
```

### Example 2: User Statistics
```python
import sqlite3

conn = sqlite3.connect('exam_platform.db')
cursor = conn.cursor()

cursor.execute('''
    SELECT 
        u.username,
        COUNT(ea.id) as attempts,
        AVG(ea.rank_score) as avg_score
    FROM users u
    LEFT JOIN exam_attempts ea ON u.id = ea.user_id
    GROUP BY u.id
''')

for row in cursor.fetchall():
    print(f"{row[0]}: {row[1]} attempts, avg score: {row[2]:.1f}")

conn.close()
```

### Example 3: Export to CSV
```python
import sqlite3
import csv

conn = sqlite3.connect('exam_platform.db')
cursor = conn.cursor()

cursor.execute('SELECT * FROM users')
users = cursor.fetchall()

with open('users_export.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['ID', 'Username', 'Email', 'Full Name', 'Created'])
    
    for user in users:
        writer.writerow([user[0], user[1], user[2], user[4], user[5]])

print("Exported to users_export.csv")
conn.close()
```

---

## 🔍 Database Location

**Default Location:** `exam_platform.db` in your project folder

**Full Path:**
```bash
# Find it with:
python -c "import os; print(os.path.abspath('exam_platform.db'))"
```

**Example Locations:**
- Windows: `C:\Users\YourName\project\exam_platform.db`
- Mac/Linux: `/home/username/project/exam_platform.db`

---

## 📱 GUI Tools for SQLite

### 1. DB Browser for SQLite (Recommended)
- **Free & Open Source**
- **Download:** https://sqlitebrowser.org/
- **Features:** Visual table editor, SQL runner, export tools

### 2. SQLiteStudio
- **Free**
- **Download:** https://sqlitestudio.pl/
- **Features:** Multiple databases, plugins, autocomplete

### 3. DBeaver
- **Free Community Edition**
- **Download:** https://dbeaver.io/
- **Features:** Universal DB tool, supports many databases

---

## ⚡ Quick Commands

```bash
# View users quickly
python quick_view_db.py

# Interactive database browser
python view_database.py

# Open in SQLite
sqlite3 exam_platform.db

# Count users
sqlite3 exam_platform.db "SELECT COUNT(*) FROM users;"

# Count attempts
sqlite3 exam_platform.db "SELECT COUNT(*) FROM exam_attempts;"

# View recent activity
sqlite3 exam_platform.db "SELECT * FROM exam_attempts ORDER BY created_at DESC LIMIT 5;"
```

---

## 🎯 What You Can See

✅ **Viewable:**
- Usernames
- Email addresses
- Full names
- Registration dates
- Login times
- Exam scores
- Rank scores
- Question history
- All statistics

❌ **Not Viewable:**
- Original passwords (they're encrypted!)
- Cannot be decrypted
- Must be reset if forgotten

---

## 💡 Pro Tips

1. **Regular Backups:**
   ```bash
   # Add to cron job / scheduled task
   cp exam_platform.db backups/exam_$(date +%Y%m%d).db
   ```

2. **Monitor Growth:**
   ```bash
   # Check database size
   du -h exam_platform.db
   ```

3. **Export Reports:**
   ```python
   # Use the view_database.py script
   # It has built-in export capabilities
   ```

4. **Safe Testing:**
   ```bash
   # Work on a copy
   cp exam_platform.db test_database.db
   # Modify test_database.db instead
   ```

---

## 🆘 Common Issues

**Q: Can I see user passwords?**
A: No! They're encrypted for security.

**Q: User forgot password?**
A: Reset it manually or have them create new account.

**Q: How to delete test users?**
A: Use the deletion scripts above or SQLite commands.

**Q: Database is locked?**
A: Close the app first, then access database.

**Q: Can I edit data directly?**
A: Yes, using SQLite commands or GUI tools, but be careful!

---

**Ready to explore your database!** 🚀

Run: `python quick_view_db.py` to get started!
