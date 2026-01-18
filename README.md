# Academic Performance Analyzer

A modular Python-based Command Line Interface (CLI) application designed to manage student records, track course performance, and analyze academic trends.

## 📌 Features
* **Student Management:** Add students with unique IDs and names.
* **Course Tracking:** Assign multiple courses and marks to each student.
* **Automated GPA Calculation:** Uses a standardized calculation logic to determine student GPAs.
* **Performance Analytics:** Rank students based on GPA and calculate class averages.
* **Data Persistence:** Saves and loads data automatically using JSON (expandable to SQLite).
* **Modular Design:** Built using OOP principles for easy maintenance and scalability.

## 📁 Project Structure
The project is organized into specific modules to separate concerns:

 academic_performance_analyzer/
 ├─ main.py          # Application entry point and CLI menu
 ├─ student.py       # Core Student class and GPA logic
 ├─ database.py      # File I/O and data persistence handling
 ├─ analytics.py     # Ranking and statistical analysis methods
 ├─ utils.py         # Input validation and UI formatting helpers
 ├─ data/            # Local storage for student records
 └─ README.md        # Documentation

## 🚀 Getting Started

### Prerequisites
* Python 3.x installed on your machine.

### Installation
1. Clone the repository or extract the project folder.
2. Navigate to the project directory:
   ```bash
   cd academic_performance_analyzer