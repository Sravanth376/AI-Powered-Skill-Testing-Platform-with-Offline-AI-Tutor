from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import json

db = SQLAlchemy()

# =====================================================
# USER MODEL
# =====================================================

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(200), nullable=False)
    full_name = db.Column(db.String(120), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime)
    is_active = db.Column(db.Boolean, default=True)
    
    # Relationship to exam attempts
    exam_attempts = db.relationship('ExamAttempt', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def set_password(self, password):
        """Hash and set user password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Verify password against hash"""
        return check_password_hash(self.password_hash, password)
    
    def update_last_login(self):
        """Update last login timestamp"""
        self.last_login = datetime.utcnow()
        db.session.commit()
    
    def get_attempt_count(self):
        """Get total number of exam attempts"""
        return len(self.exam_attempts)
    
    def get_best_score(self):
        """Get highest rank score across all attempts"""
        if not self.exam_attempts:
            return 0
        return max(attempt.rank_score for attempt in self.exam_attempts)
    
    def get_average_score(self):
        """Get average rank score across all attempts"""
        if not self.exam_attempts:
            return 0
        return sum(attempt.rank_score for attempt in self.exam_attempts) / len(self.exam_attempts)
    
    def __repr__(self):
        return f'<User {self.username}>'


# =====================================================
# EXAM ATTEMPT MODEL
# =====================================================

class ExamAttempt(db.Model):
    __tablename__ = 'exam_attempts'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Exam session info
    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime, nullable=False)
    duration_seconds = db.Column(db.Integer, nullable=False)
    
    # Basic scores
    total_questions = db.Column(db.Integer, default=20)
    correct_answers = db.Column(db.Integer, nullable=False)
    wrong_answers = db.Column(db.Integer, nullable=False)
    accuracy_percentage = db.Column(db.Float, nullable=False)
    
    # Advanced ranking metrics
    rank_score = db.Column(db.Float, nullable=False)
    rank_category = db.Column(db.String(50), nullable=False)
    percentile = db.Column(db.Integer, nullable=False)
    skill_level = db.Column(db.String(20), nullable=False)
    
    # Performance components
    base_score = db.Column(db.Float, nullable=False)
    consistency_bonus = db.Column(db.Float, default=0.0)
    progression_bonus = db.Column(db.Float, default=0.0)
    time_efficiency_bonus = db.Column(db.Float, default=0.0)
    
    # Level progression
    highest_level_reached = db.Column(db.String(20), nullable=False)
    level_progression = db.Column(db.Text)  # JSON string of level changes
    
    # Detailed data (stored as JSON)
    question_history = db.Column(db.Text, nullable=False)  # JSON array
    weak_topics = db.Column(db.Text)  # JSON object
    level_stats = db.Column(db.Text)  # JSON object
    
    # Theme preference
    theme = db.Column(db.String(10), default='light')
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_question_history(self, history_list):
        """Store question history as JSON"""
        self.question_history = json.dumps(history_list)
    
    def get_question_history(self):
        """Retrieve question history from JSON"""
        return json.loads(self.question_history) if self.question_history else []
    
    def set_weak_topics(self, topics_dict):
        """Store weak topics as JSON"""
        self.weak_topics = json.dumps(topics_dict)
    
    def get_weak_topics(self):
        """Retrieve weak topics from JSON"""
        return json.loads(self.weak_topics) if self.weak_topics else {}
    
    def set_level_stats(self, stats_dict):
        """Store level statistics as JSON"""
        self.level_stats = json.dumps(stats_dict)
    
    def get_level_stats(self):
        """Retrieve level statistics from JSON"""
        return json.loads(self.level_stats) if self.level_stats else {}
    
    def set_level_progression(self, progression_list):
        """Store level progression as JSON"""
        self.level_progression = json.dumps(progression_list)
    
    def get_level_progression(self):
        """Retrieve level progression from JSON"""
        return json.loads(self.level_progression) if self.level_progression else []
    
    def __repr__(self):
        return f'<ExamAttempt {self.id} by User {self.user_id}>'


# =====================================================
# DATABASE INITIALIZATION
# =====================================================

def init_database(app):
    """Initialize database with app context"""
    db.init_app(app)
    
    with app.app_context():
        # Create all tables
        db.create_all()
        print("✅ Database tables created successfully!")


# =====================================================
# HELPER FUNCTIONS
# =====================================================

def create_user(username, email, password, full_name):
    """
    Create a new user
    Returns: (user, error_message)
    """
    # Validation
    if User.query.filter_by(username=username).first():
        return None, "Username already exists"
    
    if User.query.filter_by(email=email).first():
        return None, "Email already registered"
    
    if len(password) < 6:
        return None, "Password must be at least 6 characters"
    
    # Create user
    user = User(
        username=username,
        email=email,
        full_name=full_name
    )
    user.set_password(password)
    
    try:
        db.session.add(user)
        db.session.commit()
        return user, None
    except Exception as e:
        db.session.rollback()
        return None, f"Error creating user: {str(e)}"


def authenticate_user(username, password):
    """
    Authenticate user with username and password
    Returns: (user, error_message)
    """
    user = User.query.filter_by(username=username).first()
    
    if not user:
        return None, "Invalid username or password"
    
    if not user.is_active:
        return None, "Account is deactivated"
    
    if not user.check_password(password):
        return None, "Invalid username or password"
    
    user.update_last_login()
    return user, None


def save_exam_attempt(user_id, session_data, metrics):
    """
    Save exam attempt to database
    
    Args:
        user_id: User ID
        session_data: Session data from Flask session
        metrics: Advanced metrics dictionary
    
    Returns: ExamAttempt object or None
    """
    try:
        # Calculate duration
        start_time = datetime.fromisoformat(session_data.get("start_time"))
        end_time = datetime.fromisoformat(session_data.get("end_time"))
        duration = int((end_time - start_time).total_seconds())
        
        # Create attempt record
        attempt = ExamAttempt(
            user_id=user_id,
            start_time=start_time,
            end_time=end_time,
            duration_seconds=duration,
            total_questions=session_data.get("asked_count", 20),
            correct_answers=session_data.get("score", 0),
            wrong_answers=session_data.get("asked_count", 20) - session_data.get("score", 0),
            accuracy_percentage=round((session_data.get("score", 0) / session_data.get("asked_count", 20)) * 100, 2),
            rank_score=metrics.get("rank_score", 0.0),
            rank_category=metrics.get("rank_category", "Beginner"),
            percentile=metrics.get("percentile", 0),
            skill_level=metrics.get("skill_level", "Beginner"),
            base_score=metrics.get("rank_score", 0.0) - metrics.get("consistency_score", 0.0) - 
                       metrics.get("difficulty_progression", 0.0) - metrics.get("time_efficiency", 0.0),
            consistency_bonus=metrics.get("consistency_score", 0.0),
            progression_bonus=metrics.get("difficulty_progression", 0.0),
            time_efficiency_bonus=metrics.get("time_efficiency", 0.0),
            highest_level_reached=metrics.get("highest_level_reached", "easy"),
            theme=session_data.get("theme", "light")
        )
        
        # Store complex data as JSON
        attempt.set_question_history(session_data.get("question_history", []))
        attempt.set_weak_topics(session_data.get("weak_topics", {}))
        attempt.set_level_stats(metrics.get("level_breakdown", {}))
        attempt.set_level_progression(session_data.get("level_progression", []))
        
        db.session.add(attempt)
        db.session.commit()
        
        return attempt
        
    except Exception as e:
        db.session.rollback()
        print(f"Error saving exam attempt: {str(e)}")
        return None


def get_user_history(user_id, limit=10):
    """
    Get user's exam history
    
    Args:
        user_id: User ID
        limit: Maximum number of attempts to return
    
    Returns: List of ExamAttempt objects
    """
    return ExamAttempt.query.filter_by(user_id=user_id)\
        .order_by(ExamAttempt.created_at.desc())\
        .limit(limit)\
        .all()


def get_user_statistics(user_id):
    """
    Get comprehensive statistics for a user
    
    Returns: Dictionary with statistics
    """
    user = User.query.get(user_id)
    if not user:
        return None
    
    attempts = ExamAttempt.query.filter_by(user_id=user_id).all()
    
    if not attempts:
        return {
            "total_attempts": 0,
            "best_score": 0,
            "average_score": 0,
            "total_questions_answered": 0,
            "total_correct": 0,
            "overall_accuracy": 0,
            "improvement_trend": 0
        }
    
    total_attempts = len(attempts)
    best_score = max(a.rank_score for a in attempts)
    average_score = sum(a.rank_score for a in attempts) / total_attempts
    total_questions = sum(a.total_questions for a in attempts)
    total_correct = sum(a.correct_answers for a in attempts)
    overall_accuracy = (total_correct / total_questions * 100) if total_questions > 0 else 0
    
    # Calculate improvement trend (last 5 vs first 5)
    if total_attempts >= 2:
        recent_avg = sum(a.rank_score for a in attempts[:min(5, total_attempts)]) / min(5, total_attempts)
        early_avg = sum(a.rank_score for a in attempts[-min(5, total_attempts):]) / min(5, total_attempts)
        improvement_trend = recent_avg - early_avg
    else:
        improvement_trend = 0
    
    return {
        "total_attempts": total_attempts,
        "best_score": round(best_score, 2),
        "average_score": round(average_score, 2),
        "total_questions_answered": total_questions,
        "total_correct": total_correct,
        "overall_accuracy": round(overall_accuracy, 2),
        "improvement_trend": round(improvement_trend, 2),
        "last_attempt_date": attempts[0].created_at,
        "member_since": user.created_at
    }