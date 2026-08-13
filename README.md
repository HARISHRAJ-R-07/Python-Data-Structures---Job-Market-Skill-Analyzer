📊 Job Market Skill Analyzer

«🐍 Python Data Structures Assignment · 📊 Job Skill Analysis · 💼 Job Market Insights»

📌 Overview

Job Market Skill Analyzer is a Python data-structures assignment that analyzes job-posting data to identify the skills most frequently requested in the dataset.

The project uses a small structured dataset containing job IDs, roles, companies, and required skills. It demonstrates practical Python concepts such as dictionaries, lists, loops, functions, string processing, sets, "Counter", list/dictionary comprehensions, lambda expressions, filtering, and file handling.

🎯 Objectives

- 📋 Display job postings in a readable format.
- ➕ Add new job postings interactively with automatically generated job IDs.
- 🧹 Clean and normalize skill text.
- ✂️ Split skill strings into individual skill tokens.
- 🔢 Calculate skill frequency and identify the most common skills.
- 📊 Generate basic statistics and insights from the job data.
- 🔎 Search for job postings based on a requested skill.
- 🧮 Filter frequently occurring skills using comprehensions and "lambda"/"filter()".
- 🔤 Create an alphabetical set of unique skills.
- 💾 Save cleaned job data to a CSV file and read it back with exception handling.

📂 Dataset

The initial dataset contains five job postings:

Job ID| Role| Company| Skills
1| Data Analyst| ABC Corp| Excel, SQL, Python
2| Data Scientist| XyZ Ltd| Python, ML, Statistics
3| Business Analyst| DataWorks| Excel, SQL, PowerBI
4| Data Engineer| InfraTech| Python, SQL, Spark
5| MLEngineer| AI Labs| Python, ML, DeepLearning

The notebook also demonstrates adding two additional postings during the interactive section: Database Administrator and Cloud Engineer.

🐍 Python Concepts Used

- 📚 Dictionary and list data structures
- 🔁 "for" loops and "zip()"
- ⚙️ Functions
- ⌨️ "input()"
- 🔤 String methods such as "lower()", "strip()", "replace()", and "split()"
- 🧩 "set()" and "sorted()"
- 🔢 "collections.Counter"
- 📝 List and dictionary comprehensions
- ⚡ "lambda" and "filter()"
- 💾 File handling with "open()"
- 🛡️ "try", "except", "else", and "finally"

📁 Project Structure

Job-Market-Skill-Analyzer/
│
├── 📄 README.md
├── 🐍 job_market_skill_analyzer.py
├── 📓 DS Assignment 01 Python Data Structures - Job Market Skill Analyzer.ipynb
├── 📊 job_skills.csv
└── 📝 skills.txt

📈 Example Results

After the two additional job postings shown in the notebook are added and the skills are cleaned, the most frequent skills include:

python: 5
sql: 4
excel: 2
ml: 2

📊 The analysis identifies 12 unique skills in the completed dataset and shows the roles that mention Python.

🚀 How to Run

▶️ Run the Python File

Make sure Python 3 is installed, then run:

python job_market_skill_analyzer.py

📓 Run the Colab Notebook

Open the ".ipynb" file in:

- 🔵 Google Colab
- 🪶 Jupyter Notebook
- 💻 Visual Studio Code with the Jupyter extension

🖥️ Output

The program can:

1. 📋 Display all job postings.
2. 🧹 Clean the skill data.
3. 🔢 Show the most frequent skills.
4. 📊 Display job and skill statistics.
5. 🔎 Search for jobs by skill.
6. 🧮 Filter skills appearing at least twice.
7. 🔤 Display unique skills alphabetically.
8. 💾 Create "job_skills.csv" containing the cleaned job records.

👨‍💻 Author

Harish Raj

🎓 Advanced Data Science Program
📚 Assignment 01 - Python Data Structures

---

⭐ If you find this project useful, feel free to explore the repository and give it a star!
