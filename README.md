# TriNexa — Python Desktop Academy

> **Learn. Code. Grow.**  
> A desktop Python learning environment built with **Python**, **CustomTkinter**, and persistent **SQLite**.

---

## 🚀 Key Features

### 1. Visual Course Roadmap (Handwritten Mind Map Grounding)
- **13 Core Python Branches**:
  1. **Basics**: Syntax, PEP 8 Indentation, Variables, Object Reference Model, Control Structures, Loops.
  2. **Functions**: Defining `def`, Arbitrary arguments `*args` / `**kwargs`, Closures & Decorators `@`.
  3. **Data Structures**: Lists, Tuples, Dictionaries, Sets, `collections.deque` / `Counter`, Comprehensions.
  4. **Object-Oriented Programming (OOP)**: Classes, Encapsulation, `@property` getters/setters, Inheritance.
  5. **File Handling**: Context managers (`with`), UTF-8 text streams, JSON serialization, CSV.
  6. **Modules & Packages**: Standard library, custom modules, virtual environments (`venv`), `pip`.
  7. **Libraries & Frameworks**: Ecosystem pillars (NumPy, Pandas, Requests, FastAPI, Flask, Django).
  8. **Concurrency**: GIL mechanics, cooperative multitasking with `asyncio`, threads vs processes.
  9. **Web Development**: REST architecture, FastAPI/Flask routing, request lifecycle.
  10. **Testing & Debugging**: `unittest`, `pytest`, assertion design, interactive `pdb` debugging.
  11. **Data Science & AI**: Vectorization, NumPy ndarrays, Pandas DataFrames, Scikit-learn API.
  12. **Tools & IDEs**: VS Code, PyCharm, Git version control, linters, type hints.
  13. **Best Practices**: SQLite parameterized queries, PEP 8 clean code, type annotations (PEP 484).
- **Dedicated Deep-Dive Tracks**:
  - **Python Data Structures & Algorithms (DSA)**: Big-O analysis, Stacks, Queues, Binary Search Trees.
  - **Machine Learning with Python**: ML pipeline, Train/Test split, Linear Regression, K-Means Clustering.

### 2. Searchable Python Reference Manual
- Complete lookup dictionary covering **Built-in Functions**, **Keywords**, and **Core Data Types**.
- **Foundational Variables Guide**: Authoritative conceptual explanation that variables in Python are dynamic name bindings/reference tags pointing to objects in memory, not a finite dictionary of words.

### 3. In-App Python Compiler & Code Sandbox
- Execute Python code directly inside the application.
- Runs in an isolated **child process** with a **5.0s execution timeout** and output buffer caps.
- Preloaded with practical templates (Hello World, Comprehensions, OOP, SQLite, Asyncio).
- Transparent execution disclaimer: Designed for safe educational experimentation.

### 4. Interactive Quizzes & Certification Exams
- Knowledge check quizzes for every curriculum module.
- Immediate educational feedback with green/red visual indicators and comprehensive explanations.
- Final Certification Exams with real-time scoring.

### 5. TriNexa Branded Course Completion Certificates
- Strict qualification criteria: **100% course lesson completion + score strictly > 70.0% on Final Exam**.
- Dynamic digital certificate preview with recipient profile name, course title, and unique verification ID.
- **Export to PDF**: Generates a vector PDF certificate using ReportLab with custom borders, gold seal, and embedded QR verification code.

### 6. Dual-Engine Socratic AI Tutor
- **Offline Socratic Mentor (Default)**: 100% offline, zero setup required. Provides progressive conceptual hints and guidance grounded in TriNexa curriculum.
- **Google Gemini AI (Online Mode)**: Optional connection to Google's Gemini 1.5 Flash API when the learner supplies their own API key in Profile settings. No private keys are hardcoded in the app.

### 7. Accounts, Persistence & Security
- Secure password hashing using **PBKDF2-HMAC-SHA256** with 100,000 iterations and unique 16-byte cryptographic salt.
- Persistent **SQLite database** stored at `trinexa/data/trinexa_database.db`.
- Reminders scheduler with native **Windows Toast notifications**.
- Complete learning activity history timeline and motivating milestone badges.

---

## 🛠️ Installation & How to Run

### Quick Start (Windows)
Double-click `run_trinexa.bat` or run in PowerShell:

```powershell
cd "c:\Users\dharm\OneDrive\Apps\CAPSTONE PROJECT\trinexa"
.\.venv\Scripts\python.exe trinexa_app.py
```

### Pre-Configured Demo Account
A default learner account is pre-initialized for instant evaluation:
- **Email**: `dharma@trinexa.dev`
- **Password**: `python2026`
*(You can also register new accounts and test the full 6-digit verification flow at any time!)*

---

## 📁 Project Structure

```
trinexa/
├── assets/
│   ├── brand/               # Brand identity graphic & handwritten mindmap
│   └── certificates/        # Exported PDF certificates
├── data/
│   ├── course_data.py       # Full curriculum data (13 mindmap branches, DSA, ML)
│   ├── reference_data.py    # Searchable reference (built-ins, keywords, types, variables)
│   ├── quiz_data.py         # Module quizzes & certification exams (>70% threshold)
│   └── trinexa_database.db  # SQLite persistent database file
├── db/
│   ├── database.py          # SQLite schema, connection manager, activity logger
│   └── models.py            # Dataclasses: Learner, Progress, Badge, Certificate, etc.
├── services/
│   ├── auth_service.py      # PBKDF2 hashing, verification, password recovery
│   ├── compiler_service.py  # Child process compiler with 5s timeout & output caps
│   ├── ai_tutor_service.py  # Dual-mode tutor (Socratic offline + Gemini online)
│   ├── certificate_service.py # ReportLab vector PDF generator & QR verification
│   └── reminder_service.py  # Daily reminder daemon & Windows Toast notification
├── ui/
│   ├── theme.py             # TriNexa design tokens (midnight navy, cyan, electric blue)
│   ├── views/               # Auth, Roadmap, Lesson, Compiler, Quiz, Reference, Progress, etc.
│   └── main_window.py       # Main window shell with responsive sidebar
├── tests/
│   ├── test_trinexa_core.py # Core test suite (8 tests, 100% passing)
│   └── test_gui_smoke.py    # CustomTkinter GUI smoke test
├── trinexa_app.py           # Application entry point
├── requirements.txt         # Pinned virtual environment dependencies
└── run_trinexa.bat          # 1-click Windows launcher
```
