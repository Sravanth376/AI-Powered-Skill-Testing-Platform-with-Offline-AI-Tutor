"""
Personalized Summary and Answer Explanations Generator
Creates unique, detailed feedback for each user based on their performance
"""

# =====================================================
# ANSWER EXPLANATIONS DATABASE
# =====================================================

PYTHON_EXPLANATIONS = {
    # Variables & Data Types
    "Variables": {
        "general": "Variables store data values. Python uses dynamic typing, so you don't need to declare variable types explicitly.",
        "tips": "Use descriptive names, follow snake_case convention, avoid reserved keywords."
    },
    "Data Types": {
        "general": "Python has several built-in data types: int (integers), float (decimals), str (strings), bool (True/False), list, dict, tuple, set.",
        "tips": "Use type() to check data types. Remember: integers don't have decimal points, strings need quotes."
    },
    
    # Control Flow
    "Conditionals": {
        "general": "if/elif/else statements control program flow based on conditions. Indentation is crucial in Python!",
        "tips": "Use comparison operators (==, !=, <, >, <=, >=) and logical operators (and, or, not)."
    },
    "Loops": {
        "general": "for loops iterate over sequences; while loops continue while condition is True. Use break to exit, continue to skip iteration.",
        "tips": "range(start, stop, step) generates number sequences. enumerate() gives both index and value."
    },
    
    # Functions
    "Functions": {
        "general": "Functions are reusable code blocks defined with 'def'. They can take parameters and return values.",
        "tips": "Use descriptive function names, add docstrings, follow DRY principle (Don't Repeat Yourself)."
    },
    
    # Data Structures
    "Lists": {
        "general": "Lists are ordered, mutable sequences. Access items by index (0-based). Support slicing, append, insert, remove.",
        "tips": "Lists are mutable - you can change them. Use list comprehensions for concise filtering/transformation."
    },
    "Dictionaries": {
        "general": "Dictionaries store key-value pairs. Fast lookup by key. Keys must be immutable (strings, numbers, tuples).",
        "tips": "Use .get(key, default) to avoid KeyError. dict.items() returns key-value pairs."
    },
    "Tuples": {
        "general": "Tuples are immutable sequences. Faster than lists for fixed data. Use for data that shouldn't change.",
        "tips": "Single-item tuples need trailing comma: (5,). Tuples can be used as dict keys."
    },
    
    # OOP
    "OOP": {
        "general": "Classes define blueprints for objects. __init__() is the constructor. self refers to the instance.",
        "tips": "Use inheritance for code reuse. Private attributes start with underscore. Methods are functions inside classes."
    },
    "Inheritance": {
        "general": "Inheritance allows classes to inherit attributes and methods from parent classes. Use super() to call parent methods.",
        "tips": "Python supports multiple inheritance. Child classes can override parent methods."
    }
}

C_EXPLANATIONS = {
    # Basics
    "basics": {
        "general": "C is a compiled, procedural language. Every program starts with main(). Statements end with semicolons.",
        "tips": "Always include necessary headers (#include). Declare variables before use. Watch for syntax errors."
    },
    "datatypes": {
        "general": "C has basic types: int, float, double, char. Each has different size and range. Use sizeof() to check size.",
        "tips": "int stores whole numbers, float/double for decimals, char for single characters. Choose based on range needed."
    },
    "operators": {
        "general": "Arithmetic (+, -, *, /, %), relational (==, !=, <, >), logical (&&, ||, !), bitwise (&, |, ^, ~, <<, >>).",
        "tips": "= assigns value, == checks equality. ++ increments, -- decrements. % gives remainder."
    },
    
    # Arrays & Pointers
    "arrays": {
        "general": "Arrays store multiple values of same type. Index starts at 0. Size must be known at compile time (for static arrays).",
        "tips": "Array name is pointer to first element. int arr[5] declares array of 5 integers. No bounds checking!"
    },
    "pointers": {
        "general": "Pointers store memory addresses. & gets address, * dereferences. Essential for dynamic memory and efficiency.",
        "tips": "int *ptr declares pointer. ptr = &var gets address. *ptr accesses value. Always initialize pointers!"
    },
    "strings": {
        "general": "C strings are char arrays ending with '\\0' (null terminator). Use string.h library functions.",
        "tips": "strcpy() copies, strcmp() compares, strlen() gets length. Always allocate space for null terminator!"
    },
    
    # Functions & Memory
    "functions": {
        "general": "Functions must be declared before use (prototype). Can pass by value or by reference (using pointers).",
        "tips": "Return type comes first. void means no return value. Use pointers to modify arguments."
    },
    "memory": {
        "general": "malloc() allocates memory dynamically. free() releases it. calloc() allocates and initializes to zero.",
        "tips": "Always check if malloc() returns NULL. Always free() allocated memory to prevent leaks!"
    },
    
    # Structures & File I/O
    "structures": {
        "general": "Structures group related variables. Access members with dot (.) operator or arrow (->) for pointers.",
        "tips": "typedef creates aliases. Structures can contain arrays, pointers, even other structures."
    },
    "fileio": {
        "general": "fopen() opens files, fclose() closes. fprintf()/fscanf() for formatted I/O. fread()/fwrite() for binary.",
        "tips": "Always check if fopen() succeeds. Remember to fclose() files. 'r' reads, 'w' writes, 'a' appends."
    },
    
    # Advanced
    "preprocessor": {
        "general": "#define creates macros, #include adds headers. #ifdef for conditional compilation.",
        "tips": "Preprocessor runs before compilation. Macros are text replacements, not functions."
    },
    "bitwise": {
        "general": "Bitwise operators work on individual bits: & (AND), | (OR), ^ (XOR), ~ (NOT), << (left shift), >> (right shift).",
        "tips": "Useful for flags, masks, efficient operations. << by n multiplies by 2^n, >> divides by 2^n."
    }
}

def get_topic_explanation(subject, topic):
    """Get explanation for a specific topic"""
    if subject == "python":
        return PYTHON_EXPLANATIONS.get(topic, {
            "general": f"This question tests your understanding of {topic}.",
            "tips": "Review the fundamentals and practice coding examples."
        })
    else:  # C
        return C_EXPLANATIONS.get(topic, {
            "general": f"This question covers {topic} concepts in C programming.",
            "tips": "Study the syntax and practice with small programs."
        })


# =====================================================
# PERSONALIZED SUMMARY GENERATION
# =====================================================

def generate_python_summary(metrics, accuracy, skill_level, weak_topics, level_breakdown):
    """Generate Python-specific personalized summary"""
    summary = {
        "opening": "",
        "performance_analysis": [],
        "strengths": [],
        "weaknesses": [],
        "recommendations": [],
        "motivational_message": "",
        "next_steps": [],
        "study_plan": ""
    }
    
    rank_score = metrics.get("rank_score", 0)
    
    # Opening statement - varies by performance
    if rank_score >= 90:
        summary["opening"] = f"🌟 Outstanding Python mastery! Your rank score of {rank_score:.1f} places you in the Elite category. You've demonstrated exceptional command of Python programming concepts."
    elif rank_score >= 75:
        summary["opening"] = f"⭐ Excellent work! With a rank score of {rank_score:.1f}, you're performing at an advanced level. Your Python skills are well-developed and you're ready for complex challenges."
    elif rank_score >= 60:
        summary["opening"] = f"💪 Strong performance! Your {rank_score:.1f} rank score shows solid Python fundamentals. You're on the right track to mastering Python programming."
    elif rank_score >= 45:
        summary["opening"] = f"📊 Good effort! Your rank score of {rank_score:.1f} indicates average proficiency. With focused practice on weak areas, you'll improve significantly."
    else:
        summary["opening"] = f"📈 You're building your Python foundation! A rank score of {rank_score:.1f} shows you're in the learning phase. Every expert was once a beginner - keep practicing!"
    
    # Performance analysis
    summary["performance_analysis"].append(f"You answered {int(accuracy)}% of questions correctly ({metrics.get('correct', 0)}/{metrics.get('total', 20)} questions).")
    
    highest_level = metrics.get("highest_level_reached", "easy")
    summary["performance_analysis"].append(f"You reached the '{highest_level}' difficulty level, showing your ability to tackle progressively challenging Python concepts.")
    
    consistency = metrics.get("consistency_score", 0)
    if consistency >= 7:
        summary["performance_analysis"].append(f"Your consistency score of {consistency:.1f}/10 is excellent - you maintained steady accuracy throughout the test.")
    elif consistency >= 4:
        summary["performance_analysis"].append(f"Your consistency score of {consistency:.1f}/10 is decent, though you had some fluctuations in performance.")
    else:
        summary["performance_analysis"].append(f"Your consistency score of {consistency:.1f}/10 suggests variable performance. Focus on building steady understanding across topics.")
    
    # Analyze strengths
    if level_breakdown:
        for level, stats in level_breakdown.items():
            if stats['total'] >= 2:
                level_acc = (stats['correct'] / stats['total'] * 100) if stats['total'] > 0 else 0
                if level_acc >= 80:
                    summary["strengths"].append(f"Strong in {level}-level Python ({level_acc:.0f}% accuracy) - you excel at {level} concepts!")
                elif level_acc >= 60:
                    summary["strengths"].append(f"Competent at {level}-level Python ({level_acc:.0f}% accuracy)")
    
    # Analyze weaknesses
    if weak_topics:
        sorted_weak = sorted(weak_topics.items(), key=lambda x: x[1], reverse=True)
        for topic, count in sorted_weak[:3]:
            if count >= 2:
                summary["weaknesses"].append({
                    "topic": topic,
                    "errors": count,
                    "severity": "High" if count >= 3 else "Medium"
                })
    
    # Recommendations based on skill level
    if skill_level == "Advanced":
        summary["recommendations"] = [
            "Challenge yourself with advanced Python projects (web scraping, APIs, machine learning)",
            "Contribute to open-source Python projects on GitHub",
            "Learn advanced concepts: decorators, generators, context managers, metaclasses",
            "Explore frameworks: Django, Flask, FastAPI for web development"
        ]
    elif skill_level == "Intermediate":
        summary["recommendations"] = [
            "Build 3-5 practical projects (web app, data analysis tool, automation script)",
            "Study Python design patterns and best practices (PEP 8)",
            "Practice data structures and algorithms in Python",
            "Learn a Python framework (Flask for web, Pandas for data)"
        ]
    else:
        summary["recommendations"] = [
            "Complete Python basics: variables, loops, functions, lists, dictionaries",
            "Solve 20-30 beginner exercises daily on platforms like HackerRank or LeetCode",
            "Build simple projects: calculator, to-do list, number guessing game",
            "Watch Python tutorial series and code along"
        ]
    
    # Motivational message
    if rank_score >= 75:
        summary["motivational_message"] = "You're in the top tier of Python programmers! Keep pushing boundaries and tackle real-world projects to cement your expertise."
    elif rank_score >= 45:
        summary["motivational_message"] = "You're making solid progress! Consistent practice and project-based learning will take you to the next level."
    else:
        summary["motivational_message"] = "Every expert programmer started where you are now. Stay curious, practice daily, and don't be afraid to make mistakes - they're how we learn!"
    
    # Next steps
    if weak_topics:
        summary["next_steps"] = [f"Priority: Master {list(weak_topics.keys())[0]} - your weakest area"]
    summary["next_steps"].append("Complete 30 minutes of Python coding daily")
    if skill_level != "Advanced":
        summary["next_steps"].append("Build one project this week using concepts you struggled with")
    
    # Study plan
    weak_count = len(weak_topics)
    if weak_count == 0:
        summary["study_plan"] = "Advance to complex topics: async programming, testing, package development."
    elif weak_count <= 2:
        summary["study_plan"] = f"Focus 70% of study time on {', '.join(list(weak_topics.keys())[:2])}. Review 30 mins daily for 1 week."
    else:
        summary["study_plan"] = f"Systematic approach: Spend 3 days on each weak topic ({', '.join(list(weak_topics.keys())[:3])}), with hands-on exercises."
    
    return summary


def generate_c_summary(metrics, accuracy, skill_level, weak_topics, level_breakdown):
    """Generate C-specific personalized summary"""
    summary = {
        "opening": "",
        "performance_analysis": [],
        "strengths": [],
        "weaknesses": [],
        "recommendations": [],
        "motivational_message": "",
        "next_steps": [],
        "study_plan": ""
    }
    
    rank_score = metrics.get("rank_score", 0)
    
    # Opening statement - C-specific language
    if rank_score >= 90:
        summary["opening"] = f"🏆 Exceptional C programming skills! Your rank score of {rank_score:.1f} demonstrates elite-level mastery of low-level programming concepts."
    elif rank_score >= 75:
        summary["opening"] = f"⚙️ Excellent C proficiency! With {rank_score:.1f} points, you've shown advanced understanding of memory management, pointers, and system programming."
    elif rank_score >= 60:
        summary["opening"] = f"💪 Strong C fundamentals! Your {rank_score:.1f} score shows you grasp core concepts. You're ready to tackle more complex system-level programming."
    elif rank_score >= 45:
        summary["opening"] = f"📊 Decent C knowledge! A {rank_score:.1f} score indicates you understand basics but need more practice with C's unique features like pointers and memory management."
    else:
        summary["opening"] = f"📈 Building C foundation! Your {rank_score:.1f} score shows you're learning. C is challenging - syntax, pointers, and memory take time to master."
    
    # Performance analysis with C-specific insights
    summary["performance_analysis"].append(f"You correctly answered {int(accuracy)}% of questions ({metrics.get('correct', 0)}/{metrics.get('total', 20)}).")
    
    highest_level = metrics.get("highest_level_reached", "easy")
    if highest_level in ["advanced", "experienced"]:
        summary["performance_analysis"].append(f"Reaching '{highest_level}' level shows you can handle complex C topics like data structures and algorithms.")
    elif highest_level == "hard":
        summary["performance_analysis"].append(f"You've progressed to '{highest_level}' level - file I/O, preprocessor directives, and bitwise operations.")
    else:
        summary["performance_analysis"].append(f"Currently at '{highest_level}' level. Focus on mastering basics before advancing to pointers and memory management.")
    
    # Strengths analysis
    if level_breakdown:
        for level, stats in level_breakdown.items():
            if stats['total'] >= 2:
                level_acc = (stats['correct'] / stats['total'] * 100) if stats['total'] > 0 else 0
                if level_acc >= 75:
                    summary["strengths"].append(f"Excellent at {level}-level C ({level_acc:.0f}% correct) - solid understanding!")
    
    # C-specific weaknesses
    if weak_topics:
        critical_topics = ['pointers', 'memory', 'arrays']
        sorted_weak = sorted(weak_topics.items(), key=lambda x: x[1], reverse=True)
        for topic, count in sorted_weak[:3]:
            severity = "Critical" if topic in critical_topics and count >= 2 else "High" if count >= 3 else "Medium"
            summary["weaknesses"].append({
                "topic": topic,
                "errors": count,
                "severity": severity
            })
    
    # C-specific recommendations
    if skill_level == "Advanced":
        summary["recommendations"] = [
            "Implement data structures from scratch: linked lists, trees, hash tables",
            "Work on systems programming: write a shell, memory allocator, or simple OS",
            "Study advanced topics: multi-threading, socket programming, kernel development",
            "Read expert C code: Linux kernel, Redis, SQLite source code"
        ]
    elif skill_level == "Intermediate":
        summary["recommendations"] = [
            "Master pointers thoroughly - they're fundamental to C",
            "Practice dynamic memory allocation and prevent memory leaks",
            "Build projects: file compression tool, simple database, text editor",
            "Learn debugging tools: gdb, valgrind for memory checking"
        ]
    else:
        summary["recommendations"] = [
            "Focus on C syntax, data types, and control structures first",
            "Practice pointer basics: declarations, dereferencing, pointer arithmetic",
            "Understand the difference between stack and heap memory",
            "Write small programs: calculator, student records, sorting algorithms"
        ]
    
    # Motivational message
    if rank_score >= 75:
        summary["motivational_message"] = "C mastery opens doors to operating systems, embedded systems, and high-performance computing. You're well-equipped for advanced systems programming!"
    elif rank_score >= 45:
        summary["motivational_message"] = "C is challenging but incredibly rewarding. You're making progress - keep practicing pointers and memory management, and it'll click!"
    else:
        summary["motivational_message"] = "C has a steep learning curve, but it teaches you how computers really work. Every bug you fix makes you a better programmer. Stay persistent!"
    
    # Next steps
    if weak_topics:
        priority_topic = list(weak_topics.keys())[0]
        if priority_topic == "pointers":
            summary["next_steps"].append("PRIORITY: Master pointers - draw memory diagrams, practice pointer arithmetic daily")
        elif priority_topic == "memory":
            summary["next_steps"].append("PRIORITY: Practice malloc/free, study memory leaks with valgrind")
        else:
            summary["next_steps"].append(f"PRIORITY: Focus on {priority_topic} - review concepts and write practice programs")
    
    summary["next_steps"].append("Write and compile C programs daily - use gcc with -Wall -Werror flags")
    if skill_level != "Advanced":
        summary["next_steps"].append("Debug your code step-by-step with gdb debugger")
    
    # Study plan
    weak_count = len(weak_topics)
    if weak_count == 0:
        summary["study_plan"] = "Advance to system programming: processes, threads, sockets, IPC mechanisms."
    elif "pointers" in weak_topics or "memory" in weak_topics:
        summary["study_plan"] = "CRITICAL: Spend 2 weeks exclusively on pointers and memory management. Draw diagrams, use debuggers, practice daily."
    elif weak_count <= 2:
        summary["study_plan"] = f"Dedicate 1 hour daily to {', '.join(list(weak_topics.keys())[:2])} with hands-on coding and debugging."
    else:
        summary["study_plan"] = f"Week-by-week plan: Master one topic per week - {', '.join(list(weak_topics.keys())[:4])}. Code examples for each."
    
    return summary


def generate_personalized_summary(subject, metrics, accuracy, skill_level, weak_topics):
    """Generate subject-specific personalized summary"""
    level_breakdown = metrics.get("level_breakdown", {})
    
    if subject == "python":
        return generate_python_summary(metrics, accuracy, skill_level, weak_topics, level_breakdown)
    else:  # C
        return generate_c_summary(metrics, accuracy, skill_level, weak_topics, level_breakdown)