"""
Local AI Summary Engine - Rule-Based Natural Language Generation
Generates unique, personalized performance summaries without external APIs.

Uses seed-based randomization, synonym substitution, sentence template variation,
and dynamic paragraph construction to create unique text for every exam attempt.
"""

import random
import hashlib
from datetime import datetime

# =====================================================
# SYNONYM & PHRASE BANKS
# =====================================================

OPENING_ADJECTIVES = {
    "elite": ["Outstanding", "Exceptional", "Remarkable", "Brilliant", "Phenomenal", "Superb", "Magnificent"],
    "advanced": ["Excellent", "Impressive", "Commendable", "Noteworthy", "Splendid", "Admirable", "Strong"],
    "intermediate": ["Solid", "Decent", "Respectable", "Promising", "Encouraging", "Fair", "Reasonable"],
    "beginner": ["Building", "Growing", "Developing", "Emerging", "Progressing", "Starting", "Learning"]
}

PERFORMANCE_VERBS = [
    "demonstrated", "showcased", "displayed", "exhibited", "shown", "revealed", "proved", "illustrated"
]

SKILL_DESCRIPTORS = {
    "high": ["mastery", "expertise", "command", "proficiency", "fluency", "deep understanding"],
    "mid": ["competence", "solid grasp", "working knowledge", "good foundation", "practical understanding"],
    "low": ["foundational awareness", "basic understanding", "introductory knowledge", "early grasp"]
}

TRANSITION_PHRASES = [
    "Notably,", "Interestingly,", "It's worth highlighting that", "Looking deeper,",
    "From the data,", "What stands out is that", "A closer look reveals that",
    "Significantly,", "Importantly,", "Particularly,"
]

ENCOURAGEMENT_PHRASES = [
    "Keep pushing forward", "Stay the course", "Continue your momentum", "Keep up the excellent work",
    "Don't stop here", "You're on the right track", "The journey continues", "You're making real progress",
    "Every step matters", "Your dedication shows"
]

WEAKNESS_INTROS = [
    "Your analysis reveals that {topic} needs more attention.",
    "The data shows {topic} as an area where focused practice would help.",
    "There's room to grow in {topic} — targeted exercises will make a difference.",
    "{topic} appears to be a challenge area. Strategic practice can turn this around.",
    "Consider dedicating extra time to {topic} to shore up this gap.",
    "Your {topic} performance suggests revisiting core concepts would be beneficial.",
    "{topic} is where your biggest gains are waiting — focus here for rapid improvement."
]

STRENGTH_DESCRIPTIONS = [
    "You've shown real strength in {topic} with {acc:.0f}% accuracy — keep building on this.",
    "Your {topic} skills are impressive at {acc:.0f}% — this is a solid foundation.",
    "{topic} is clearly in your comfort zone ({acc:.0f}% accuracy). Excellent work!",
    "With {acc:.0f}% accuracy in {topic}, you've demonstrated genuine competence.",
    "Your command of {topic} ({acc:.0f}% correct) is commendable — a true strong suit.",
    "{topic} performance at {acc:.0f}% shows you've internalized these concepts well."
]

# =====================================================
# PYTHON-SPECIFIC CONTENT
# =====================================================

PYTHON_TOPIC_ADVICE = {
    "Variables": [
        "Practice variable naming conventions and scope rules",
        "Write 5 programs using different data types and variable swapping",
        "Study Python's memory model — understand how assignment works under the hood"
    ],
    "Data Types": [
        "Create a cheat sheet of all Python data types with examples",
        "Practice type conversion between int, float, str, and bool",
        "Build a program that demonstrates mutable vs immutable types"
    ],
    "Loops": [
        "Implement classic loop patterns: countdown, accumulator, search",
        "Convert between for and while loops to understand equivalence",
        "Practice nested loops with pattern printing exercises"
    ],
    "Functions": [
        "Write 10 functions with different parameter patterns (default, *args, **kwargs)",
        "Practice recursion with factorial, fibonacci, and tree traversal",
        "Study lambda functions and higher-order functions (map, filter, reduce)"
    ],
    "Lists": [
        "Master list comprehensions — rewrite 5 for-loops as comprehensions",
        "Practice slicing with diverse step values and negative indices",
        "Implement sorting algorithms on lists without using built-in sort"
    ],
    "Dictionaries": [
        "Build a phone book or inventory system using dictionaries",
        "Practice nested dictionaries and accessing deep values",
        "Study dict methods: .get(), .items(), .values(), .setdefault()"
    ],
    "OOP": [
        "Create a class hierarchy: Animal → Dog/Cat with method overriding",
        "Practice encapsulation with private attributes and property decorators",
        "Implement dunder methods: __str__, __repr__, __len__, __eq__"
    ],
    "Conditionals": [
        "Write a grading system using if/elif/else chains",
        "Practice ternary expressions for concise conditional logic",
        "Study truthiness/falsiness of different Python objects"
    ],
    "Inheritance": [
        "Build a shape hierarchy with area() and perimeter() overrides",
        "Study the MRO (Method Resolution Order) in multiple inheritance",
        "Practice super() usage in constructor chains"
    ],
    "Tuples": [
        "Use tuples for function return values and unpacking",
        "Practice named tuples for readable data structures",
        "Understand when to use tuples vs lists for performance"
    ]
}

C_TOPIC_ADVICE = {
    "basics": [
        "Write programs using all C operators — arithmetic, relational, logical, bitwise",
        "Practice printf/scanf with different format specifiers",
        "Study type sizes using sizeof() across different platforms"
    ],
    "arrays": [
        "Implement array rotation, reversal, and searching algorithms",
        "Practice 2D arrays with matrix operations (addition, transpose)",
        "Study the relationship between arrays and pointers in C"
    ],
    "pointers": [
        "Draw memory diagrams for every pointer operation you write",
        "Practice pointer arithmetic with arrays and strings",
        "Study double pointers and their use in dynamic data structures"
    ],
    "functions": [
        "Write functions using pass-by-value and pass-by-reference (pointers)",
        "Implement recursive solutions: factorial, fibonacci, tower of hanoi",
        "Study function pointers and callback patterns"
    ],
    "strings": [
        "Implement string operations without using string.h functions",
        "Practice string reversal, palindrome check, and word count",
        "Study buffer overflow prevention and safe string handling"
    ],
    "structures": [
        "Create a student/employee management system using structs",
        "Practice nested structures and arrays of structures",
        "Study typedef and self-referential structures for linked lists"
    ],
    "fileio": [
        "Write a program that reads, processes, and writes CSV data",
        "Practice binary file I/O with fread/fwrite",
        "Build a simple log file system with error handling"
    ],
    "memory": [
        "Practice malloc/calloc/realloc with proper error checking",
        "Build a dynamic array that grows automatically",
        "Study memory leak detection using tools like Valgrind"
    ],
    "datatypes": [
        "Create a reference chart of all C data types with ranges",
        "Practice type casting — implicit vs explicit conversions",
        "Study unsigned vs signed behavior and overflow scenarios"
    ],
    "operators": [
        "Write programs demonstrating bitwise operators for flags/masks",
        "Practice operator precedence with complex expressions",
        "Study short-circuit evaluation in logical operators"
    ],
    "preprocessor": [
        "Write macros with arguments and understand their pitfalls",
        "Practice conditional compilation with #ifdef/#ifndef",
        "Study header guards and #pragma once"
    ],
    "bitwise": [
        "Implement bit manipulation: set, clear, toggle, check individual bits",
        "Practice bitwise shift operators for multiplication/division by powers of 2",
        "Build a simple flags system using bitwise OR and AND"
    ]
}

# =====================================================
# TONE/PERSONALITY PROFILES
# =====================================================

TONE_PROFILES = {
    "encouraging": {
        "opening_suffix": [
            "Your effort is clearly paying off!",
            "This shows real dedication!",
            "You should feel proud of this result!",
            "Great job putting in the work!",
            "Your hard work is evident!"
        ],
        "weakness_approach": "Here are some friendly suggestions to boost your skills:",
        "closing_tone": "Remember, every expert was once a beginner. You've got this! 🌟"
    },
    "analytical": {
        "opening_suffix": [
            "Let's break down what the numbers tell us.",
            "Here's a data-driven analysis of your performance.",
            "The metrics reveal interesting patterns.",
            "Let's examine the key performance indicators.",
            "A detailed look at your assessment data follows."
        ],
        "weakness_approach": "Data analysis identifies these areas for optimization:",
        "closing_tone": "Focus on the metrics, track your progress, and the results will follow. 📊"
    },
    "coaching": {
        "opening_suffix": [
            "Let me guide you through your results.",
            "Here's your performance coaching breakdown.",
            "As your coach, here's what I see in your performance.",
            "Let's work through your results together.",
            "Here's a strategic look at where you stand."
        ],
        "weakness_approach": "As your coach, here's the training plan for improvement:",
        "closing_tone": "Train smart, stay consistent, and you'll see breakthroughs. 💪"
    },
    "motivational": {
        "opening_suffix": [
            "Every score tells a story of growth!",
            "This is just one chapter in your learning journey!",
            "Your potential is bigger than any single test!",
            "Think of this as a stepping stone to greatness!",
            "The fact that you're here shows commitment!"
        ],
        "weakness_approach": "These are your biggest opportunities for growth — embrace them:",
        "closing_tone": "The only limit is the one you set for yourself. Keep coding, keep growing! 🚀"
    }
}

# =====================================================
# CORE AI ENGINE
# =====================================================

def _create_seed(username, timestamp, score):
    """Create a deterministic seed from user data so the same exam always gets the same summary."""
    seed_string = f"{username}_{timestamp}_{score}"
    seed_hash = hashlib.md5(seed_string.encode()).hexdigest()
    return int(seed_hash[:8], 16)


def _pick(rng, choices):
    """Pick a random item from a list using the seeded RNG."""
    return choices[rng.randint(0, len(choices) - 1)]


def _pick_n(rng, choices, n):
    """Pick n unique random items from a list."""
    if n >= len(choices):
        return list(choices)
    selected = []
    available = list(choices)
    for _ in range(min(n, len(available))):
        idx = rng.randint(0, len(available) - 1)
        selected.append(available.pop(idx))
    return selected


def _generate_opening(rng, rank_score, accuracy, subject, username, tone):
    """Generate a unique opening paragraph."""
    subject_name = "Python" if subject == "python" else "C programming"
    
    if rank_score >= 90:
        level_key = "elite"
        skill_desc = _pick(rng, SKILL_DESCRIPTORS["high"])
    elif rank_score >= 75:
        level_key = "advanced"
        skill_desc = _pick(rng, SKILL_DESCRIPTORS["high"])
    elif rank_score >= 45:
        level_key = "intermediate"
        skill_desc = _pick(rng, SKILL_DESCRIPTORS["mid"])
    else:
        level_key = "beginner"
        skill_desc = _pick(rng, SKILL_DESCRIPTORS["low"])
    
    adj = _pick(rng, OPENING_ADJECTIVES[level_key])
    verb = _pick(rng, PERFORMANCE_VERBS)
    suffix = _pick(rng, tone["opening_suffix"])
    
    templates = [
        f"🧠 {adj} performance! With a rank score of {rank_score:.1f} and {accuracy:.0f}% accuracy, you've {verb} {skill_desc} of {subject_name}. {suffix}",
        f"🧠 {adj}! Scoring {rank_score:.1f} with {accuracy:.0f}% accuracy {verb} genuine {skill_desc} in {subject_name}. {suffix}",
        f"🧠 {adj} result in {subject_name}! Your {rank_score:.1f} rank score and {accuracy:.0f}% accuracy {verb} {skill_desc}. {suffix}",
        f"🧠 A truly {adj.lower()} assessment! You've achieved {rank_score:.1f} points with {accuracy:.0f}% accuracy, showing {skill_desc} of {subject_name}. {suffix}"
    ]
    
    return _pick(rng, templates)


def _generate_performance_analysis(rng, metrics, accuracy, subject):
    """Generate unique performance analysis points."""
    points = []
    rank_score = metrics.get("rank_score", 0)
    consistency = metrics.get("consistency_score", 0)
    highest_level = metrics.get("highest_level_reached", "easy")
    time_eff = metrics.get("time_efficiency", 0)
    level_breakdown = metrics.get("level_breakdown", {})
    
    # Accuracy analysis
    if accuracy >= 80:
        templates = [
            f"You answered {accuracy:.0f}% of questions correctly — that's an elite-level accuracy rate.",
            f"With {accuracy:.0f}% correct answers, your accuracy is in the top tier of performance.",
            f"An accuracy of {accuracy:.0f}% demonstrates strong conceptual understanding across topics."
        ]
    elif accuracy >= 60:
        templates = [
            f"Your {accuracy:.0f}% accuracy shows a solid grasp of most concepts tested.",
            f"With {accuracy:.0f}% correct answers, you've demonstrated competence with room to grow.",
            f"Scoring {accuracy:.0f}% accuracy indicates reliable knowledge that can be elevated further."
        ]
    else:
        templates = [
            f"Your {accuracy:.0f}% accuracy tells us there are specific areas to strengthen.",
            f"With {accuracy:.0f}% correct, focused practice on weak topics will drive rapid improvement.",
            f"An accuracy of {accuracy:.0f}% shows foundations are forming — targeted study will accelerate growth."
        ]
    points.append(_pick(rng, templates))
    
    # Level progression analysis
    level_names = {"easy": "foundational", "intermediate": "intermediate", "hard": "challenging", 
                   "advanced": "advanced", "experienced": "expert-level"}
    level_desc = level_names.get(highest_level, highest_level)
    
    transition = _pick(rng, TRANSITION_PHRASES)
    points.append(f"{transition} you reached the {level_desc} difficulty tier ('{highest_level}'), which reflects your ability to handle progressively harder problems.")
    
    # Consistency analysis
    if consistency >= 7:
        points.append(f"Your consistency bonus of {consistency:.1f}/10 is excellent — you maintained steady performance without major drops, indicating reliable knowledge retention.")
    elif consistency >= 4:
        points.append(f"A consistency score of {consistency:.1f}/10 shows moderate stability. Some performance fluctuations suggest certain topics need reinforcement.")
    elif consistency > 0:
        points.append(f"Your consistency score of {consistency:.1f}/10 indicates variable performance across questions. Building more uniform understanding will boost this metric.")
    
    # Time efficiency
    if time_eff >= 5:
        points.append("Your pacing was optimal — you balanced speed with accuracy, earning the maximum time efficiency bonus.")
    elif time_eff >= 3:
        points.append("Your time management was good, though fine-tuning your pace could earn additional bonus points.")
    elif time_eff > 0:
        points.append("Consider adjusting your pace — spending 30-45 seconds per question tends to yield the best results.")
    
    # Level-specific insight
    if level_breakdown:
        best_level = None
        best_acc = 0
        for level, stats in level_breakdown.items():
            if stats.get("total", 0) >= 2:
                level_acc = (stats.get("correct", 0) / stats["total"]) * 100
                if level_acc > best_acc:
                    best_acc = level_acc
                    best_level = level
        
        if best_level and best_acc >= 70:
            points.append(f"Your strongest performance tier was '{best_level}' level at {best_acc:.0f}% accuracy — a noteworthy achievement.")
    
    return points


def _generate_strengths(rng, level_breakdown, subject):
    """Generate unique strength descriptions."""
    strengths = []
    
    if not level_breakdown:
        return strengths
    
    for level, stats in level_breakdown.items():
        if stats.get("total", 0) >= 2:
            acc = (stats.get("correct", 0) / stats["total"]) * 100
            if acc >= 70:
                template = _pick(rng, STRENGTH_DESCRIPTIONS)
                strengths.append(template.format(topic=f"{level}-level questions", acc=acc))
    
    return strengths


def _generate_weakness_analysis(rng, weak_topics, subject):
    """Generate unique weakness descriptions with actionable advice."""
    weaknesses = []
    
    if not weak_topics:
        return weaknesses
    
    sorted_weak = sorted(weak_topics.items(), key=lambda x: x[1], reverse=True)
    
    topic_advice_db = PYTHON_TOPIC_ADVICE if subject == "python" else C_TOPIC_ADVICE
    
    for topic, count in sorted_weak[:4]:
        severity = "Critical" if count >= 3 else "High" if count >= 2 else "Medium"
        intro = _pick(rng, WEAKNESS_INTROS).format(topic=topic)
        
        # Get specific advice
        advice_list = topic_advice_db.get(topic, [
            f"Review {topic} fundamentals with hands-on examples",
            f"Practice {topic} problems daily for one week",
            f"Study {topic} concepts and write 5 programs focusing on this area"
        ])
        specific_advice = _pick(rng, advice_list)
        
        weaknesses.append({
            "topic": topic,
            "errors": count,
            "severity": severity,
            "analysis": intro,
            "advice": specific_advice
        })
    
    return weaknesses


def _generate_recommendations(rng, skill_level, weak_topics, subject, rank_score):
    """Generate unique, actionable recommendations."""
    recommendations = []
    topic_advice_db = PYTHON_TOPIC_ADVICE if subject == "python" else C_TOPIC_ADVICE
    
    # Priority recommendation based on weakest topic
    if weak_topics:
        weakest_topic = max(weak_topics, key=weak_topics.get)
        advice_list = topic_advice_db.get(weakest_topic, [f"Focus on mastering {weakest_topic} through daily practice"])
        recommendations.append(f"🎯 PRIORITY: {_pick(rng, advice_list)}")
    
    # Skill-level based recommendations
    if subject == "python":
        if skill_level == "Advanced":
            pool = [
                "Build a REST API using Flask/FastAPI to apply your knowledge practically",
                "Explore metaclasses, descriptors, and the Python data model",
                "Contribute to a Python open-source project — real-world code sharpens skills",
                "Implement design patterns (Factory, Observer, Strategy) in Python",
                "Build a web scraper or automation tool to solve a real problem",
                "Study async/await and concurrent programming patterns",
                "Write a Python package and publish it to PyPI"
            ]
        elif skill_level == "Intermediate":
            pool = [
                "Build 3 mini-projects: web app, data processor, and command-line tool",
                "Study list/dict comprehensions until they become second nature",
                "Practice error handling with try/except in real scenarios",
                "Learn file I/O operations and build a data parsing tool",
                "Study Python's itertools and collections modules",
                "Implement a small project using classes and inheritance",
                "Practice writing unit tests with pytest"
            ]
        else:
            pool = [
                "Complete 10 simple programs: calculator, guessing game, to-do list",
                "Master variables, loops, and conditionals through daily coding",
                "Write functions for common operations and practice calling them",
                "Study Python string methods — they appear frequently in assessments",
                "Use Python Tutor (pythontutor.com) to visualize code execution",
                "Practice reading code before writing — understanding existing code builds intuition",
                "Solve 5 easy problems daily on HackerRank or LeetCode"
            ]
    else:  # C
        if skill_level == "Advanced":
            pool = [
                "Implement a hash table from scratch with collision handling",
                "Build a memory allocator using sbrk() and free list management",
                "Study Linux system calls and write a simple shell",
                "Implement a thread-safe data structure using pthreads",
                "Read and analyze Redis or SQLite source code",
                "Build a simple network server using sockets",
                "Practice writing Makefiles for multi-file C projects"
            ]
        elif skill_level == "Intermediate":
            pool = [
                "Draw memory diagrams for every pointer program you write",
                "Build a linked list library with all operations (insert, delete, search, reverse)",
                "Practice dynamic memory allocation with error handling",
                "Implement a file-based student records system",
                "Study the stack vs heap memory model deeply",
                "Debug C programs using GDB — learn breakpoints and step execution",
                "Build a simple text editor using ncurses"
            ]
        else:
            pool = [
                "Master printf/scanf format specifiers through practice",
                "Write programs for each control structure: if, switch, for, while, do-while",
                "Practice array operations: sorting, searching, insertion",
                "Study the difference between = (assignment) and == (comparison)",
                "Compile with gcc -Wall -Werror to catch all warnings",
                "Use online compilers (repl.it, onlinegdb.com) for quick practice",
                "Write 5 small programs daily focusing on syntax accuracy"
            ]
    
    recommendations.extend(_pick_n(rng, pool, 3))
    
    return recommendations


def _generate_next_steps(rng, weak_topics, skill_level, rank_score, subject):
    """Generate unique, prioritized next steps."""
    steps = []
    
    if weak_topics:
        weakest = max(weak_topics, key=weak_topics.get)
        step_templates = [
            f"📌 Dedicate 30 minutes daily to {weakest} — your highest-impact improvement area",
            f"📌 Start with {weakest}: review concepts, then solve 5 practice problems",
            f"📌 Day 1 priority: revisit {weakest} fundamentals and work through examples"
        ]
        steps.append(_pick(rng, step_templates))
    
    # General practice steps
    general_steps = [
        "Take another exam in 3-5 days to measure your improvement",
        "Review the questions you got wrong — understanding mistakes prevents repeating them",
        "Build a small project using the concepts from this assessment",
        "Teach what you learned to someone else — explaining solidifies understanding",
        "Set a daily 20-minute coding practice routine",
        "Write notes on each topic you struggled with — active recall beats passive reading",
        "Create flashcards for key concepts and review them daily"
    ]
    
    steps.extend(_pick_n(rng, general_steps, 3))
    
    return steps


def _generate_study_plan(rng, weak_topics, skill_level, rank_score, subject):
    """Generate a unique personalized study plan."""
    topic_advice_db = PYTHON_TOPIC_ADVICE if subject == "python" else C_TOPIC_ADVICE
    subject_name = "Python" if subject == "python" else "C"
    
    if not weak_topics:
        advanced_plans = [
            f"Your {subject_name} fundamentals are solid. Focus on advanced topics: build real projects, explore frameworks, and contribute to open source. Dedicate 1 hour daily to challenging problems.",
            f"With no significant weak areas, it's time to level up. Spend this week on a practical {subject_name} project that pushes your limits. Aim for production-quality code.",
            f"You've mastered the basics. Your 7-day plan: (1-2) Advanced topic deep-dive, (3-4) Build a mini-project, (5-6) Code review and optimization, (7) Mock assessment."
        ]
        return _pick(rng, advanced_plans)
    
    weak_list = list(weak_topics.keys())[:3]
    
    if len(weak_list) == 1:
        topic = weak_list[0]
        advice = topic_advice_db.get(topic, [f"Practice {topic} daily"])[0] if topic in topic_advice_db else f"Practice {topic} daily"
        plans = [
            f"Single-focus plan for this week: dedicate 45 minutes daily to {topic}. {advice}. By day 7, retake the exam to validate improvement.",
            f"Your one priority is {topic}. Spend 4 days mastering the concepts, 2 days on practice problems, and 1 day on a mini-project using {topic}.",
            f"Concentrated effort on {topic} will yield the fastest results. Day 1-3: Study concepts. Day 4-5: Practice exercises. Day 6-7: Build something using {topic}."
        ]
    elif len(weak_list) == 2:
        plans = [
            f"Split your week: Days 1-3 on {weak_list[0]}, Days 4-6 on {weak_list[1]}, Day 7 for mixed practice and self-assessment.",
            f"Dual-track plan: Alternate between {weak_list[0]} and {weak_list[1]} every other day. 30 minutes theory + 30 minutes practice per session.",
            f"Week plan: Mon/Wed/Fri focus on {weak_list[0]}. Tue/Thu focus on {weak_list[1]}. Weekend: build a small project combining both."
        ]
    else:
        plans = [
            f"Structured approach: Focus one topic per 2 days — {', '.join(weak_list)}. Each session: 20 min theory, 30 min coding practice, 10 min review.",
            f"Priority queue: Start with {weak_list[0]} (highest errors), then {weak_list[1]}, then {weak_list[2]}. Spend 2 days per topic with hands-on exercises.",
            f"Your 7-day bootcamp: Days 1-2: {weak_list[0]}. Days 3-4: {weak_list[1]}. Days 5-6: {weak_list[2]}. Day 7: comprehensive review exam."
        ]
    
    return _pick(rng, plans)


def _generate_motivational(rng, rank_score, skill_level, tone):
    """Generate a unique motivational closing."""
    encouragement = _pick(rng, ENCOURAGEMENT_PHRASES)
    closing = tone["closing_tone"]
    
    if rank_score >= 75:
        middles = [
            "You're performing at an elite level. The mastery you've built opens doors to real-world projects and advanced challenges.",
            "This level of expertise is rare. Channel it into building something meaningful — a project, a contribution, a product.",
            "Your performance puts you in the top bracket. Use this confidence to tackle problems that once seemed impossible."
        ]
    elif rank_score >= 45:
        middles = [
            "You're in the growth zone — where learning compounds fastest. Consistent daily practice will push you to the next level.",
            "The foundation is there. Now it's about depth and consistency. Each practice session builds on the last.",
            "You're closer to mastery than you think. The gap between good and great is just focused, deliberate practice."
        ]
    else:
        middles = [
            "Every programmer started exactly where you are. The ones who succeeded are the ones who kept coding through the struggle.",
            "Programming is a skill that rewards persistence above all else. Each line of code you write makes you better.",
            "Don't let a score define your potential. The fact that you're practicing and taking assessments shows the right mindset."
        ]
    
    middle = _pick(rng, middles)
    return f"{encouragement} — {middle} {closing}"


# =====================================================
# MAIN API
# =====================================================

def generate_ai_summary(username, metrics, accuracy, skill_level, weak_topics, subject, timestamp=None):
    """
    Generate a unique, personalized AI summary without external APIs.
    
    Uses seed-based randomization to ensure:
    - Same exam attempt always generates the same summary (deterministic)
    - Different attempts generate different summaries (unique)
    
    Args:
        username: User's name
        metrics: Performance metrics dictionary
        accuracy: Accuracy percentage (0-100)
        skill_level: 'Beginner', 'Intermediate', or 'Advanced'
        weak_topics: Dict of {topic: error_count}
        subject: 'python' or 'c'
        timestamp: Optional timestamp string for seed
    
    Returns:
        Dictionary with all summary sections
    """
    if timestamp is None:
        timestamp = datetime.now().isoformat()
    
    rank_score = metrics.get("rank_score", 0)
    level_breakdown = metrics.get("level_breakdown", {})
    
    # Create deterministic seed
    seed = _create_seed(username, timestamp, rank_score)
    rng = random.Random(seed)
    
    # Select a personality tone
    tone_name = _pick(rng, list(TONE_PROFILES.keys()))
    tone = TONE_PROFILES[tone_name]
    
    # Generate all sections
    summary = {
        "opening": _generate_opening(rng, rank_score, accuracy, subject, username, tone),
        "performance_analysis": _generate_performance_analysis(rng, metrics, accuracy, subject),
        "strengths": _generate_strengths(rng, level_breakdown, subject),
        "weaknesses": _generate_weakness_analysis(rng, weak_topics, subject),
        "weakness_intro": tone["weakness_approach"],
        "recommendations": _generate_recommendations(rng, skill_level, weak_topics, subject, rank_score),
        "motivational_message": _generate_motivational(rng, rank_score, skill_level, tone),
        "next_steps": _generate_next_steps(rng, weak_topics, skill_level, rank_score, subject),
        "study_plan": _generate_study_plan(rng, weak_topics, skill_level, rank_score, subject),
        "tone": tone_name,
        "generated_by": "Local AI Engine v1.0"
    }
    
    return summary
