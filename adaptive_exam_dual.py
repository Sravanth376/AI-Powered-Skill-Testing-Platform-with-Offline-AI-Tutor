import csv

# =====================================================
# GLOBAL CONFIGURATION
# =====================================================
PYTHON_DATASET = "python_mcq_dataset.csv"
C_DATASET = "c_mcq_dataset.csv"
MAX_QUESTIONS = 20

LEVEL_SEQUENCE = [
    "easy",
    "intermediate",
    "hard",
    "advanced",
    "experienced"
]

# =====================================================
# LEARNING RESOURCE DATABASE
# =====================================================

PYTHON_RESOURCES = {
    "Variables": {
        "notes": "Understand how variables store values and follow naming rules.",
        "task": "Write a program to swap two numbers without using a third variable."
    },
    "Data Types": {
        "notes": "Learn int, float, string, boolean, and type conversion.",
        "task": "Accept user input and display its data type."
    },
    "Loops": {
        "notes": "Practice for loop and while loop with conditions.",
        "task": "Print all even numbers between 1 and 100."
    },
    "Functions": {
        "notes": "Understand function definition, parameters, and return.",
        "task": "Create a function to check prime numbers."
    },
    "Lists": {
        "notes": "Learn list indexing, slicing, and built-in methods.",
        "task": "Perform insert, delete, and search operations on a list."
    },
    "OOP": {
        "notes": "Understand class, object, constructor, and methods.",
        "task": "Create a Student class with attributes and methods."
    }
}

C_RESOURCES = {
    "basics": {
        "notes": "Master C syntax, data types, operators, and control structures.",
        "task": "Write a program using if-else and loops to find factorial."
    },
    "arrays": {
        "notes": "Learn array declaration, initialization, and manipulation.",
        "task": "Create a program to find the largest element in an array."
    },
    "pointers": {
        "notes": "Understand pointer declaration, dereferencing, and arithmetic.",
        "task": "Write a program to swap two numbers using pointers."
    },
    "functions": {
        "notes": "Learn function declaration, definition, and parameter passing.",
        "task": "Create recursive function to calculate Fibonacci sequence."
    },
    "strings": {
        "notes": "Master string handling and string library functions.",
        "task": "Implement string reverse without using library functions."
    },
    "structures": {
        "notes": "Understand structure definition, initialization, and access.",
        "task": "Create a student structure and implement operations."
    },
    "fileio": {
        "notes": "Learn file operations: open, read, write, and close.",
        "task": "Write a program to copy contents from one file to another."
    },
    "memory": {
        "notes": "Understand dynamic memory allocation: malloc, calloc, free.",
        "task": "Implement dynamic array allocation and deallocation."
    },
    "linkedlist": {
        "notes": "Master linked list creation, insertion, and deletion.",
        "task": "Implement singly linked list with all operations."
    },
    "stack": {
        "notes": "Understand stack operations: push, pop, peek.",
        "task": "Implement stack using arrays or linked list."
    }
}

def get_learning_resources(subject):
    """Get learning resources for a subject"""
    if subject == "python":
        return PYTHON_RESOURCES
    elif subject == "c":
        return C_RESOURCES
    else:
        return {}

# =====================================================
# LOAD QUESTIONS FROM CSV
# =====================================================

def load_questions(subject="python"):
    """
    Reads CSV file and organizes questions by difficulty level.
    
    Args:
        subject: 'python' or 'c'
    
    Returns:
        Dictionary with questions organized by level
    """
    
    dataset_file = PYTHON_DATASET if subject == "python" else C_DATASET
    
    question_bank = {
        "easy": [],
        "intermediate": [],
        "hard": [],
        "advanced": [],
        "experienced": []
    }

    try:
        with open(dataset_file, newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)

            for row in reader:
                level = row.get("level")

                if level in question_bank:
                    question_bank[level].append(row)
        
        print(f"✅ Loaded {subject.upper()} questions successfully!")
        return question_bank
        
    except FileNotFoundError:
        print(f"❌ Error: {dataset_file} not found!")
        return question_bank
    except Exception as e:
        print(f"❌ Error loading {subject} questions: {str(e)}")
        return question_bank

# =====================================================
# GET SUBJECT INFO
# =====================================================

SUBJECTS = {
    "python": {
        "name": "Python Programming",
        "icon": "🐍",
        "description": "Test your Python knowledge with adaptive difficulty",
        "topics": ["Variables", "Data Types", "Loops", "Functions", "OOP", "Lists", "Dictionaries"]
    },
    "c": {
        "name": "C Programming",
        "icon": "⚙️",
        "description": "Master C programming with progressive challenges",
        "topics": ["Basics", "Arrays", "Pointers", "Functions", "Structures", "File I/O", "Memory Management"]
    }
}

def get_subject_info(subject):
    """Get information about a subject"""
    return SUBJECTS.get(subject, {})

def get_all_subjects():
    """Get all available subjects"""
    return SUBJECTS