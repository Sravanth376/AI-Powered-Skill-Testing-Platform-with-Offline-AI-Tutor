"""
Study Plan AI Engine — Generates detailed, personalized study plans
No external APIs — pure rule-based NLG with intelligent analysis
"""
import hashlib
import random
from datetime import datetime


# =====================================================
# KNOWLEDGE BASE — Topics, Exercises, Challenges
# =====================================================

PYTHON_TOPICS = {
    'Variables & Data Types': {
        'subtopics': ['integers', 'floats', 'strings', 'booleans', 'type casting', 'None type'],
        'exercises': [
            'Write a temperature converter (Celsius ↔ Fahrenheit)',
            'Create a tip calculator with different tip percentages',
            'Build a unit converter (km/miles, kg/lbs)',
            'Implement a simple interest calculator',
            'Create a BMI calculator with health categories'
        ],
        'concepts': 'Focus on understanding mutable vs immutable types, type coercion rules, and f-string formatting.',
        'difficulty_progression': ['basic assignments', 'type conversions', 'string formatting', 'complex expressions']
    },
    'Control Flow': {
        'subtopics': ['if/elif/else', 'ternary operator', 'match-case (3.10+)', 'nested conditions'],
        'exercises': [
            'Build a grade classifier (A/B/C/D/F) with +/- modifiers',
            'Create a leap year checker with full edge cases',
            'Implement a simple calculator with error handling',
            'Build a password strength validator',
            'Create a tax bracket calculator'
        ],
        'concepts': 'Master short-circuit evaluation, truthy/falsy values, and guard clauses for cleaner code.',
        'difficulty_progression': ['simple if/else', 'nested conditions', 'complex boolean logic', 'guard clauses']
    },
    'Loops': {
        'subtopics': ['for loops', 'while loops', 'break/continue', 'enumerate', 'zip', 'comprehensions'],
        'exercises': [
            'Print multiplication tables (1-12) with aligned formatting',
            'Find all prime numbers up to N using Sieve of Eratosthenes',
            'Build a number guessing game with attempts tracking',
            'Create a pattern printer (triangles, diamonds, pyramids)',
            'Implement FizzBuzz with multiple rule extensions'
        ],
        'concepts': 'Understand loop optimization, when to use for vs while, and list comprehension performance benefits.',
        'difficulty_progression': ['basic iteration', 'nested loops', 'comprehensions', 'generator expressions']
    },
    'Functions': {
        'subtopics': ['parameters', 'return values', '*args/**kwargs', 'lambda', 'closures', 'decorators'],
        'exercises': [
            'Create a decorator that logs function execution time',
            'Build a memoization decorator for fibonacci',
            'Implement a function pipeline/composition utility',
            'Create a retry decorator with exponential backoff',
            'Build a validation decorator for function arguments'
        ],
        'concepts': 'Focus on first-class functions, closure scoping rules, and the decorator pattern.',
        'difficulty_progression': ['basic functions', 'default parameters', 'closures', 'decorators']
    },
    'Data Structures': {
        'subtopics': ['lists', 'tuples', 'dictionaries', 'sets', 'collections module', 'named tuples'],
        'exercises': [
            'Implement a frequency counter for words in text',
            'Build a contact book with search and CRUD operations',
            'Create a shopping cart with quantity management',
            'Implement a simple in-memory cache with TTL',
            'Build a student grade tracker with statistics'
        ],
        'concepts': 'Understand time complexity of operations, when to use each structure, and dictionary comprehensions.',
        'difficulty_progression': ['list operations', 'dict manipulation', 'nested structures', 'custom data types']
    },
    'OOP': {
        'subtopics': ['classes', 'inheritance', 'polymorphism', 'encapsulation', 'magic methods', 'abstract classes'],
        'exercises': [
            'Design a bank account system with inheritance (Savings/Checking)',
            'Build a shape hierarchy with area/perimeter calculations',
            'Create a library management system with OOP',
            'Implement an employee payroll system',
            'Build a card game framework with deck/hand/player classes'
        ],
        'concepts': 'Master the SOLID principles, composition over inheritance, and Pythonic magic methods.',
        'difficulty_progression': ['basic classes', 'inheritance', 'polymorphism', 'design patterns']
    },
    'File Handling': {
        'subtopics': ['reading', 'writing', 'CSV', 'JSON', 'context managers', 'pathlib'],
        'exercises': [
            'Build a CSV data analyzer that computes statistics',
            'Create a JSON config file manager with validation',
            'Implement a log file parser with filtering',
            'Build a file organizer that sorts by extension',
            'Create a simple note-taking app with file persistence'
        ],
        'concepts': 'Always use context managers, understand encoding issues, and prefer pathlib over os.path.',
        'difficulty_progression': ['read/write text', 'CSV processing', 'JSON handling', 'binary files']
    },
    'Error Handling': {
        'subtopics': ['try/except', 'custom exceptions', 'finally', 'exception chaining', 'logging'],
        'exercises': [
            'Add comprehensive error handling to a calculator',
            'Create custom exceptions for a banking system',
            'Build a robust file processor with retry logic',
            'Implement input validation with descriptive errors',
            'Create an error reporting system with logging'
        ],
        'concepts': 'Follow EAFP principle, create specific exception hierarchies, and never catch bare exceptions.',
        'difficulty_progression': ['basic try/except', 'specific exceptions', 'custom exceptions', 'exception chains']
    },
    'Modules & Packages': {
        'subtopics': ['imports', 'virtual environments', 'pip', '__init__.py', 'relative imports'],
        'exercises': [
            'Structure a utility library with proper packaging',
            'Create a CLI tool with argparse',
            'Build a reusable math utilities package',
            'Implement a plugin system using dynamic imports',
            'Create a package with proper setup.py'
        ],
        'concepts': 'Understand import mechanics, circular import solutions, and package distribution.',
        'difficulty_progression': ['basic imports', 'package structure', 'relative imports', 'distribution']
    },
    'String Operations': {
        'subtopics': ['slicing', 'methods', 'regex', 'f-strings', 'encoding'],
        'exercises': [
            'Build a text analyzer (word count, char frequency, etc.)',
            'Create a simple regex-based email validator',
            'Implement a Caesar cipher encoder/decoder',
            'Build a markdown to HTML converter (basic)',
            'Create a string similarity checker'
        ],
        'concepts': 'Strings are immutable sequences. Master regex basics and understand Unicode handling.',
        'difficulty_progression': ['basic methods', 'slicing patterns', 'regex basics', 'advanced regex']
    }
}

C_TOPICS = {
    'Variables & Data Types': {
        'subtopics': ['int', 'float', 'double', 'char', 'sizeof', 'type modifiers'],
        'exercises': [
            'Write a program to display sizes of all C data types',
            'Create a temperature converter with precision control',
            'Build a program showing integer overflow behavior',
            'Implement type casting examples with edge cases',
            'Create a binary representation printer'
        ],
        'concepts': 'Understand memory layout, signed vs unsigned, and implicit type conversion rules.',
        'difficulty_progression': ['declarations', 'type sizes', 'casting', 'bit manipulation']
    },
    'Control Flow': {
        'subtopics': ['if/else', 'switch-case', 'ternary operator', 'goto'],
        'exercises': [
            'Build a menu-driven calculator using switch-case',
            'Create a day-of-week finder',
            'Implement a number classifier (even/odd/prime/perfect)',
            'Build a simple CLI menu system',
            'Create a state machine using switch-case'
        ],
        'concepts': 'Master fall-through behavior in switch, avoid goto, and understand branch prediction basics.',
        'difficulty_progression': ['simple conditions', 'switch-case', 'nested logic', 'state machines']
    },
    'Loops': {
        'subtopics': ['for', 'while', 'do-while', 'nested loops', 'break/continue'],
        'exercises': [
            'Print Pascal\'s triangle up to N rows',
            'Implement bubble sort with step-by-step output',
            'Build a matrix multiplication program',
            'Create a prime number sieve',
            'Implement a spiral matrix printer'
        ],
        'concepts': 'Understand loop invariants, off-by-one errors, and when do-while is preferred.',
        'difficulty_progression': ['basic loops', 'nested loops', 'loop optimization', 'algorithm loops']
    },
    'Functions': {
        'subtopics': ['prototypes', 'parameters', 'return types', 'recursion', 'function pointers'],
        'exercises': [
            'Implement recursive factorial with memoization',
            'Build a sorting library with function pointer callbacks',
            'Create a calculator using function pointers',
            'Implement Tower of Hanoi with move counter',
            'Build a generic comparison function with void pointers'
        ],
        'concepts': 'Master pass-by-value vs pass-by-reference, stack frames, and function pointer syntax.',
        'difficulty_progression': ['basic functions', 'recursion', 'function pointers', 'callback patterns']
    },
    'Arrays': {
        'subtopics': ['1D arrays', '2D arrays', 'string arrays', 'array vs pointer', 'VLAs'],
        'exercises': [
            'Implement linear and binary search',
            'Build a matrix operations library (add, multiply, transpose)',
            'Create a student marks database with arrays',
            'Implement array rotation algorithms',
            'Build a dynamic array (growable array)'
        ],
        'concepts': 'Arrays decay to pointers. Understand bounds checking responsibility and cache-friendly access.',
        'difficulty_progression': ['basic operations', '2D arrays', 'array algorithms', 'dynamic arrays']
    },
    'Pointers': {
        'subtopics': ['basics', 'pointer arithmetic', 'pointers to pointers', 'void pointers', 'const pointers'],
        'exercises': [
            'Implement a swap function using pointers',
            'Build a dynamic stack using pointers',
            'Create a linked list with full CRUD operations',
            'Implement pointer-based string functions (strlen, strcpy)',
            'Build a memory pool allocator'
        ],
        'concepts': 'Pointers are C\'s most powerful and dangerous feature. Master NULL checks and dangling pointer prevention.',
        'difficulty_progression': ['basic pointers', 'pointer arithmetic', 'double pointers', 'void pointers']
    },
    'Strings': {
        'subtopics': ['char arrays', 'string.h functions', 'string manipulation', 'buffer management'],
        'exercises': [
            'Implement your own strlen, strcmp, strcpy, strcat',
            'Build a word counter and reverser',
            'Create a simple string tokenizer',
            'Implement palindrome checker without library functions',
            'Build a basic text encryption program'
        ],
        'concepts': 'C strings are null-terminated char arrays. Always check buffer sizes to prevent overflows.',
        'difficulty_progression': ['basic string ops', 'string.h usage', 'custom implementations', 'buffer management']
    },
    'Structures': {
        'subtopics': ['struct basics', 'nested structs', 'struct pointers', 'unions', 'typedef', 'bit fields'],
        'exercises': [
            'Create a student database with struct operations',
            'Build a date/time library with validation',
            'Implement a linked list using structs',
            'Create a simple file record system',
            'Build a complex number arithmetic library'
        ],
        'concepts': 'Structures provide data organization. Understand padding, alignment, and struct pointer arrow operator.',
        'difficulty_progression': ['basic structs', 'nested structs', 'struct pointers', 'self-referential']
    },
    'Memory Management': {
        'subtopics': ['malloc/calloc/realloc/free', 'memory leaks', 'stack vs heap', 'valgrind'],
        'exercises': [
            'Build a dynamic array with auto-resizing',
            'Create a memory leak detector wrapper',
            'Implement a simple garbage collector concept',
            'Build a dynamic string library',
            'Create a custom allocator with memory pooling'
        ],
        'concepts': 'Always free what you allocate. Use valgrind to detect leaks. Understand stack vs heap lifetimes.',
        'difficulty_progression': ['basic malloc/free', 'realloc patterns', 'leak prevention', 'custom allocators']
    },
    'File I/O': {
        'subtopics': ['fopen/fclose', 'fread/fwrite', 'fprintf/fscanf', 'binary files', 'file positioning'],
        'exercises': [
            'Build a student record file manager',
            'Create a simple database with binary files',
            'Implement a log file rotation system',
            'Build a file diff tool',
            'Create a binary file hex dump viewer'
        ],
        'concepts': 'Always check return values. Use binary mode for data files. Close files in reverse order of opening.',
        'difficulty_progression': ['text files', 'formatted I/O', 'binary files', 'file positioning']
    }
}

DAILY_SCHEDULE_TEMPLATES = {
    'beginner': {
        'morning': {'duration': '30 min', 'activity': 'Concept Review & Notes', 'icon': '📖'},
        'afternoon': {'duration': '45 min', 'activity': 'Guided Practice Problems', 'icon': '💻'},
        'evening': {'duration': '20 min', 'activity': 'Quick Revision & Flash Cards', 'icon': '🧠'}
    },
    'intermediate': {
        'morning': {'duration': '20 min', 'activity': 'Review Previous Day Concepts', 'icon': '📖'},
        'afternoon': {'duration': '60 min', 'activity': 'Build Mini-Projects', 'icon': '🛠️'},
        'evening': {'duration': '30 min', 'activity': 'Solve Coding Challenges', 'icon': '🏆'}
    },
    'advanced': {
        'morning': {'duration': '15 min', 'activity': 'Read Advanced Documentation', 'icon': '📚'},
        'afternoon': {'duration': '90 min', 'activity': 'Real-World Project Work', 'icon': '🚀'},
        'evening': {'duration': '30 min', 'activity': 'Code Review & Optimization', 'icon': '🔍'}
    }
}

MOTIVATIONAL_QUOTES = [
    "The expert in anything was once a beginner.",
    "Code is like humor. When you have to explain it, it's bad.",
    "First, solve the problem. Then, write the code.",
    "The only way to learn a new programming language is by writing programs in it.",
    "Programming isn't about what you know; it's about what you can figure out.",
    "Every expert was once a beginner. Every pro was once an amateur.",
    "The best time to plant a tree was 20 years ago. The second best time is now.",
    "It's not about being the best. It's about being better than you were yesterday.",
    "Consistency beats intensity. Show up every day.",
    "Debugging is twice as hard as writing code. So write simple code."
]


def _get_skill_tier(score, accuracy):
    """Determine skill tier from score and accuracy."""
    if score >= 85 and accuracy >= 85:
        return 'advanced'
    elif score >= 55 or accuracy >= 60:
        return 'intermediate'
    return 'beginner'


def _identify_weak_topics(attempts, subject):
    """Analyze attempts to find specific weak topics."""
    topic_stats = {}
    for attempt in attempts:
        if attempt.get('subject') != subject:
            continue
        answers = attempt.get('answers_data', [])
        if isinstance(answers, str):
            import json
            try:
                answers = json.loads(answers)
            except:
                continue
        for ans in answers:
            if not isinstance(ans, dict):
                continue
            topic = ans.get('topic', 'General')
            if topic not in topic_stats:
                topic_stats[topic] = {'correct': 0, 'total': 0}
            topic_stats[topic]['total'] += 1
            if ans.get('is_correct') or ans.get('correct', False):
                topic_stats[topic]['correct'] += 1
    
    weak = []
    for topic, stats in topic_stats.items():
        if stats['total'] >= 2:
            acc = (stats['correct'] / stats['total']) * 100
            if acc < 65:
                weak.append({
                    'topic': topic,
                    'accuracy': round(acc, 1),
                    'correct': stats['correct'],
                    'total': stats['total'],
                    'gap': round(65 - acc, 1)
                })
    
    weak.sort(key=lambda x: x['accuracy'])
    return weak


def _build_weekly_plan(tier, subject, weak_topics, score):
    """Build a detailed 4-week plan with daily activities."""
    topics_db = PYTHON_TOPICS if subject == 'python' else C_TOPICS
    weeks = []
    
    # Determine focus areas
    if weak_topics:
        focus_topics = [w['topic'] for w in weak_topics[:4]]
    else:
        all_topics = list(topics_db.keys())
        focus_topics = all_topics[:4]
    
    week_themes = {
        'beginner': [
            {'theme': 'Foundation Building', 'goal': 'Master the basics', 'daily_problems': 5, 'target_accuracy': 60},
            {'theme': 'Core Concepts', 'goal': 'Build problem-solving skills', 'daily_problems': 8, 'target_accuracy': 65},
            {'theme': 'Practice & Apply', 'goal': 'Apply concepts in small projects', 'daily_problems': 10, 'target_accuracy': 70},
            {'theme': 'Review & Test', 'goal': 'Consolidate learning and self-assess', 'daily_problems': 12, 'target_accuracy': 75}
        ],
        'intermediate': [
            {'theme': 'Weakness Elimination', 'goal': 'Target your weak areas', 'daily_problems': 10, 'target_accuracy': 75},
            {'theme': 'Project-Based Learning', 'goal': 'Build real applications', 'daily_problems': 8, 'target_accuracy': 80},
            {'theme': 'Advanced Patterns', 'goal': 'Learn design patterns & best practices', 'daily_problems': 12, 'target_accuracy': 82},
            {'theme': 'Mastery Challenge', 'goal': 'Push beyond your comfort zone', 'daily_problems': 15, 'target_accuracy': 85}
        ],
        'advanced': [
            {'theme': 'Deep Dive', 'goal': 'Understand internal mechanics', 'daily_problems': 8, 'target_accuracy': 88},
            {'theme': 'System Design', 'goal': 'Build production-grade solutions', 'daily_problems': 5, 'target_accuracy': 90},
            {'theme': 'Performance & Optimization', 'goal': 'Write efficient, optimized code', 'daily_problems': 6, 'target_accuracy': 92},
            {'theme': 'Expert Level', 'goal': 'Teach others and contribute', 'daily_problems': 5, 'target_accuracy': 95}
        ]
    }
    
    templates = week_themes.get(tier, week_themes['intermediate'])
    
    for i, template in enumerate(templates):
        focus_topic_name = focus_topics[i] if i < len(focus_topics) else focus_topics[0]
        topic_data = topics_db.get(focus_topic_name, {})
        
        exercises = topic_data.get('exercises', ['Practice problems from textbook'])
        subtopics = topic_data.get('subtopics', [])
        progression = topic_data.get('difficulty_progression', [])
        
        # Build daily breakdown
        days = []
        day_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        for d in range(7):
            if d < 5:  # Weekdays
                ex_idx = d % len(exercises)
                days.append({
                    'day': day_names[d],
                    'focus': subtopics[d % len(subtopics)] if subtopics else focus_topic_name,
                    'exercise': exercises[ex_idx],
                    'problems': template['daily_problems'],
                    'type': 'practice'
                })
            elif d == 5:  # Saturday
                days.append({
                    'day': 'Saturday',
                    'focus': 'Mini Project',
                    'exercise': f'Build a small project combining {focus_topic_name} concepts',
                    'problems': template['daily_problems'] // 2,
                    'type': 'project'
                })
            else:  # Sunday
                days.append({
                    'day': 'Sunday',
                    'focus': 'Review & Rest',
                    'exercise': 'Review notes, revisit tough problems, light practice',
                    'problems': template['daily_problems'] // 3,
                    'type': 'review'
                })
        
        weeks.append({
            'week': i + 1,
            'theme': template['theme'],
            'goal': template['goal'],
            'focus_topic': focus_topic_name,
            'daily_problems': template['daily_problems'],
            'target_accuracy': template['target_accuracy'],
            'key_concepts': topic_data.get('concepts', ''),
            'progression': progression,
            'days': days
        })
    
    return weeks


def _build_priority_matrix(weak_topics, score, accuracy):
    """Build a priority matrix (urgent/important grid)."""
    matrix = {
        'urgent_important': [],     # Do FIRST
        'important_not_urgent': [],  # Schedule
        'urgent_not_important': [],  # Quick wins
        'not_urgent_not_important': []  # Low priority
    }
    
    for topic in weak_topics:
        if topic['accuracy'] < 40:
            matrix['urgent_important'].append({
                'topic': topic['topic'],
                'action': f"Intensive review — accuracy at {topic['accuracy']}%",
                'time': '1 hour daily',
                'icon': '🔴'
            })
        elif topic['accuracy'] < 55:
            matrix['important_not_urgent'].append({
                'topic': topic['topic'],
                'action': f"Scheduled practice — accuracy at {topic['accuracy']}%",
                'time': '45 min daily',
                'icon': '🟡'
            })
        else:
            matrix['urgent_not_important'].append({
                'topic': topic['topic'],
                'action': f"Quick revision — accuracy at {topic['accuracy']}%",
                'time': '20 min daily',
                'icon': '🟢'
            })
    
    # Add general improvements
    if score < 60:
        matrix['urgent_important'].append({
            'topic': 'Overall Score',
            'action': 'Daily practice exam simulation',
            'time': '30 min daily',
            'icon': '🔴'
        })
    
    if accuracy < 70:
        matrix['important_not_urgent'].append({
            'topic': 'Accuracy',
            'action': 'Focus on understanding, not speed',
            'time': 'Every session',
            'icon': '🟡'
        })
    
    return matrix


def _build_coding_challenges(tier, subject, weak_topics):
    """Generate specific coding challenges based on skill level and weak areas."""
    topics_db = PYTHON_TOPICS if subject == 'python' else C_TOPICS
    challenges = []
    
    # Get exercises from weak topics
    for wt in weak_topics[:3]:
        topic_data = topics_db.get(wt['topic'], {})
        exercises = topic_data.get('exercises', [])
        progression = topic_data.get('difficulty_progression', [])
        
        difficulty_idx = 0 if tier == 'beginner' else (1 if tier == 'intermediate' else 2)
        difficulty_label = progression[min(difficulty_idx, len(progression)-1)] if progression else 'practice'
        
        for ex in exercises[:2]:
            challenges.append({
                'topic': wt['topic'],
                'challenge': ex,
                'difficulty': difficulty_label,
                'estimated_time': '30 min' if tier == 'beginner' else ('45 min' if tier == 'intermediate' else '60 min'),
                'is_weak_area': True
            })
    
    # Add general challenges
    general_topics = [t for t in topics_db.keys() if t not in [w['topic'] for w in weak_topics[:3]]]
    for gt in general_topics[:2]:
        topic_data = topics_db.get(gt, {})
        exercises = topic_data.get('exercises', [])
        if exercises:
            challenges.append({
                'topic': gt,
                'challenge': exercises[0],
                'difficulty': 'practice',
                'estimated_time': '20 min',
                'is_weak_area': False
            })
    
    return challenges[:8]


def _build_milestones(tier, score, subject):
    """Generate milestone targets."""
    milestones = []
    
    if tier == 'beginner':
        milestones = [
            {'target': 'Week 1', 'goal': f'Score above {min(score + 10, 100):.0f} on next exam', 'icon': '🎯'},
            {'target': 'Week 2', 'goal': 'Complete 5 practice exercises without help', 'icon': '💪'},
            {'target': 'Week 3', 'goal': 'Build your first mini-project', 'icon': '🛠️'},
            {'target': 'Week 4', 'goal': f'Achieve 70%+ accuracy on exam', 'icon': '🏆'}
        ]
    elif tier == 'intermediate':
        milestones = [
            {'target': 'Week 1', 'goal': 'Eliminate weakest topic gap', 'icon': '🎯'},
            {'target': 'Week 2', 'goal': f'Score above {min(score + 15, 100):.0f} consistently', 'icon': '📈'},
            {'target': 'Week 3', 'goal': 'Build a real-world application', 'icon': '🛠️'},
            {'target': 'Week 4', 'goal': f'Achieve 85%+ accuracy', 'icon': '🏆'}
        ]
    else:
        milestones = [
            {'target': 'Week 1', 'goal': 'Master internals of a complex topic', 'icon': '🧠'},
            {'target': 'Week 2', 'goal': 'Contribute to an open-source project', 'icon': '🌍'},
            {'target': 'Week 3', 'goal': f'Score above {min(score + 5, 100):.0f} consistently', 'icon': '📈'},
            {'target': 'Week 4', 'goal': 'Mentor a beginner or write a tutorial', 'icon': '🏆'}
        ]
    
    return milestones


def _generate_study_summary(tier, subject, score, accuracy, weak_topics, timestamp):
    """Generate a unique AI-written summary paragraph."""
    seed_str = f"{subject}_{score}_{accuracy}_{timestamp}_{len(weak_topics)}"
    seed = int(hashlib.md5(seed_str.encode()).hexdigest()[:8], 16)
    rng = random.Random(seed)
    
    subj_name = 'Python' if subject == 'python' else 'C Programming'
    
    openers = [
        f"Based on a thorough analysis of your {subj_name} performance data",
        f"After carefully evaluating your {subj_name} learning trajectory",
        f"Your {subj_name} assessment results reveal clear patterns",
        f"A deep dive into your {subj_name} performance metrics shows"
    ]
    
    if tier == 'beginner':
        assessments = [
            f"you're building a solid foundation with a current score of {score:.1f}. While there's room for growth, your trajectory shows promise.",
            f"your score of {score:.1f} indicates you're in the early stages of mastering {subj_name}. This plan will accelerate your progress significantly.",
            f"at {score:.1f} points, you're establishing core competencies. This structured plan will help you break through to the next level."
        ]
    elif tier == 'intermediate':
        assessments = [
            f"you've developed solid {subj_name} skills with a score of {score:.1f}. To reach the next tier, targeted practice on specific topics is key.",
            f"your {score:.1f} score demonstrates good {subj_name} proficiency. The focus now shifts to eliminating gaps and building advanced skills.",
            f"with a {score:.1f} score and {accuracy:.0f}% accuracy, you have a strong foundation. This plan targets the specific areas that will push you to mastery."
        ]
    else:
        assessments = [
            f"your impressive {score:.1f} score shows advanced {subj_name} mastery. This plan focuses on deepening expertise and maintaining peak performance.",
            f"at {score:.1f} points with {accuracy:.0f}% accuracy, you're performing at a high level. The focus is now on optimization and expert-level challenges.",
            f"your strong {score:.1f} score places you in the advanced tier. This plan is designed to push you toward complete mastery."
        ]
    
    weak_mention = ""
    if weak_topics:
        top_weak = [w['topic'] for w in weak_topics[:3]]
        if len(top_weak) == 1:
            weak_mention = f" Your primary area for improvement is **{top_weak[0]}**."
        elif len(top_weak) == 2:
            weak_mention = f" Priority focus areas include **{top_weak[0]}** and **{top_weak[1]}**."
        else:
            weak_mention = f" Key areas to strengthen: **{', '.join(top_weak[:2])}**, and **{top_weak[2]}**."
    
    opener = rng.choice(openers)
    assessment = rng.choice(assessments)
    quote = rng.choice(MOTIVATIONAL_QUOTES)
    
    summary = f"{opener}, {assessment}{weak_mention}\n\n💡 *\"{quote}\"*"
    
    return summary


def generate_study_plan(username, subject, score, accuracy, skill_level, attempts, timestamp=None):
    """
    Main entry point — generates a comprehensive, personalized study plan.
    
    Returns a dict with:
    - summary: AI-generated overview paragraph
    - tier: beginner/intermediate/advanced
    - daily_schedule: recommended daily time blocks
    - weekly_plan: 4-week detailed plan with daily breakdowns
    - priority_matrix: urgent/important grid
    - coding_challenges: specific exercises to complete
    - milestones: weekly targets
    - resources: curated study resources
    - stats: computed learning stats
    """
    if timestamp is None:
        timestamp = datetime.now().isoformat()
    
    tier = _get_skill_tier(score, accuracy)
    weak_topics = _identify_weak_topics(attempts, subject)
    
    # Build all components
    summary = _generate_study_summary(tier, subject, score, accuracy, weak_topics, timestamp)
    daily_schedule = DAILY_SCHEDULE_TEMPLATES.get(tier, DAILY_SCHEDULE_TEMPLATES['intermediate'])
    weekly_plan = _build_weekly_plan(tier, subject, weak_topics, score)
    priority_matrix = _build_priority_matrix(weak_topics, score, accuracy)
    coding_challenges = _build_coding_challenges(tier, subject, weak_topics)
    milestones = _build_milestones(tier, score, subject)
    
    # Resources based on subject
    if subject == 'python':
        resources = [
            {'title': 'Python Official Tutorial', 'url': 'https://docs.python.org/3/tutorial/', 'type': 'Documentation', 'icon': '📖'},
            {'title': 'Real Python', 'url': 'https://realpython.com/', 'type': 'Tutorials', 'icon': '🎓'},
            {'title': 'LeetCode', 'url': 'https://leetcode.com/problemset/', 'type': 'Practice', 'icon': '💻'},
            {'title': 'Python Weekly Newsletter', 'url': 'https://www.pythonweekly.com/', 'type': 'Newsletter', 'icon': '📬'},
            {'title': 'Automate the Boring Stuff', 'url': 'https://automatetheboringstuff.com/', 'type': 'Book', 'icon': '📚'},
            {'title': 'Project Euler', 'url': 'https://projecteuler.net/', 'type': 'Challenges', 'icon': '🧮'}
        ]
    else:
        resources = [
            {'title': 'Learn-C.org', 'url': 'https://www.learn-c.org/', 'type': 'Tutorial', 'icon': '📖'},
            {'title': 'C Programming Exercises', 'url': 'https://www.w3resource.com/c-programming-exercises/', 'type': 'Practice', 'icon': '💻'},
            {'title': 'Beej\'s Guide to C', 'url': 'https://beej.us/guide/bgc/', 'type': 'Book', 'icon': '📚'},
            {'title': 'GDB Online Debugger', 'url': 'https://www.onlinegdb.com/', 'type': 'Tools', 'icon': '🔧'},
            {'title': 'C Reference', 'url': 'https://en.cppreference.com/w/c', 'type': 'Reference', 'icon': '📋'},
            {'title': 'HackerRank C', 'url': 'https://www.hackerrank.com/domains/c', 'type': 'Challenges', 'icon': '🏆'}
        ]
    
    # Compute stats
    total_study_hours = {'beginner': 6.5, 'intermediate': 7.5, 'advanced': 9}[tier]
    target_score = min(score + {'beginner': 15, 'intermediate': 12, 'advanced': 5}[tier], 100)
    
    return {
        'summary': summary,
        'tier': tier,
        'tier_label': tier.capitalize(),
        'daily_schedule': daily_schedule,
        'weekly_plan': weekly_plan,
        'priority_matrix': priority_matrix,
        'coding_challenges': coding_challenges,
        'milestones': milestones,
        'resources': resources,
        'weak_topics': weak_topics,
        'stats': {
            'current_score': round(score, 1),
            'current_accuracy': round(accuracy, 1),
            'target_score': round(target_score, 1),
            'total_weekly_hours': total_study_hours,
            'daily_problems': weekly_plan[0]['daily_problems'] if weekly_plan else 10,
            'weak_topic_count': len(weak_topics),
            'study_days': 28
        },
        'generated_by': 'Study Plan AI v1.0',
        'generated_at': timestamp
    }
