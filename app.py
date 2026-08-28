from flask import Flask, render_template

app = Flask(__name__)

PROJECTS = [
    {
        "title": "County Population Analyzer",
        "description": (
            "Analyzed population data from multiple counties using two-dimensional "
            "vectors and custom functions for organizing, searching, and calculating statistics."
        ),
        "tech": ["C++", "2D Vectors", "Data Analysis"],
        "icon": "📊",
    },
    {
        "title": "Street Parking Rules Checker",
        "description": (
            "Built a program that determines whether street parking is allowed based on "
            "posted restrictions and user input using Boolean logic and input validation."
        ),
        "tech": ["C++", "Boolean Logic", "Input Validation"],
        "icon": "🚗",
    },
    {
        "title": "Word Guessing Game",
        "description": (
            "Created an interactive word game using conditional logic while strengthening "
            "my debugging, formatting, and problem-solving skills."
        ),
        "tech": ["C++", "Conditionals", "Debugging"],
        "icon": "🎮",
    },
    {
        "title": "Donation Tracker",
        "description": (
            "Built a donation management program that stores donor information, reads and "
            "writes text files, and calculates donation totals using object-oriented programming."
        ),
        "tech": ["C++", "File I/O", "OOP"],
        "icon": "💜",
    },
    {
        "title": "Bank Account Manager",
        "description": (
            "Created a banking system that can create, delete, search, and manage accounts "
            "while storing account information efficiently with STL containers."
        ),
        "tech": ["C++", "STL", "std::map", "OOP"],
        "icon": "🏦",
    },
    {
        "title": "Leftover Food Tracker",
        "description": (
            "Built a web-based food tracking app for adding, deleting, and viewing leftover "
            "food records while generating suggestions for reducing food waste."
        ),
        "tech": ["C++", "Crow", "JSON", "REST"],
        "icon": "🥡",
    },
    {
        "title": "Champions League Guessing Game",
        "description": (
            "Built a web application where users guess Champions League winners by year. "
            "A C++ Crow server processes HTTP requests and returns a simple web interface."
        ),
        "tech": ["C++", "Crow", "HTTP", "HTML"],
        "icon": "⚽",
    },
]

@app.route("/")
def home():
    return render_template("index.html", projects=PROJECTS)

if __name__ == "__main__":
    app.run(debug=True)
