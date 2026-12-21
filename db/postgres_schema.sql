-- PostgreSQL Database Schema for Skill Testing Platform
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Users Table
CREATE TABLE IF NOT EXISTS users (
    id            UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    username      VARCHAR(80) UNIQUE NOT NULL,
    email         VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name     VARCHAR(120) NOT NULL,
    created_at    TIMESTAMPTZ DEFAULT NOW(),
    last_login    TIMESTAMPTZ,
    is_active     BOOLEAN DEFAULT TRUE
);

-- Exam Attempts Table
CREATE TABLE IF NOT EXISTS exam_attempts (
    id                    UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id               UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    subject               VARCHAR(50) NOT NULL DEFAULT 'python',
    start_time            TIMESTAMPTZ NOT NULL,
    end_time              TIMESTAMPTZ NOT NULL,
    duration_seconds      INTEGER NOT NULL,
    total_questions       INTEGER DEFAULT 20,
    correct_answers       INTEGER NOT NULL,
    wrong_answers         INTEGER NOT NULL,
    accuracy_percentage   REAL NOT NULL,
    rank_score            REAL NOT NULL,
    rank_category         VARCHAR(80) NOT NULL,
    percentile            INTEGER NOT NULL,
    skill_level           VARCHAR(50) NOT NULL,
    base_score            REAL NOT NULL,
    consistency_bonus     REAL DEFAULT 0.0,
    progression_bonus     REAL DEFAULT 0.0,
    time_efficiency_bonus REAL DEFAULT 0.0,
    highest_level_reached VARCHAR(50) NOT NULL,
    level_progression     JSONB,
    question_history      JSONB NOT NULL,
    weak_topics           JSONB,
    level_stats           JSONB,
    theme                 VARCHAR(20) DEFAULT 'dark',
    created_at            TIMESTAMPTZ DEFAULT NOW()
);

-- Chat History Table
CREATE TABLE IF NOT EXISTS chat_history (
    id         UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id    UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    role       VARCHAR(20) NOT NULL,
    content    TEXT NOT NULL,
    language   VARCHAR(50) DEFAULT 'General',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Response Cache Table
CREATE TABLE IF NOT EXISTS response_cache (
    id         UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    question   TEXT NOT NULL,
    embedding  TEXT NOT NULL,
    answer     TEXT NOT NULL,
    language   VARCHAR(50) DEFAULT 'General',
    category   VARCHAR(50) DEFAULT 'CHAT',
    hit_count  INTEGER DEFAULT 1,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    last_used  TIMESTAMPTZ DEFAULT NOW()
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_users_username ON users(username);
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_exam_user_subject ON exam_attempts(user_id, subject);
CREATE INDEX IF NOT EXISTS idx_chat_user ON chat_history(user_id);
