"""
Job Market Skill Analyzer
Advanced Data Science Program - Assignment 01: Python Data Structures

This script implements the tasks demonstrated in the accompanying Colab notebook:
- Display job postings
- Add job postings interactively
- Clean and normalize skills
- Extract and count skills
- Generate basic statistics
- Search jobs by skill
- Filter skills using list comprehension and lambda
- Sort unique skills alphabetically
- Save and read job data from a CSV file
"""

from collections import Counter


# Dataset
job_data = {
    "Job_ID": [1, 2, 3, 4, 5],
    "Role": [
        "Data Analyst",
        "Data Scientist",
        "Business Analyst",
        "Data Engineer",
        "MLEngineer",
    ],
    "Company": ["ABC Corp", "XyZ Ltd", "DataWorks", "InfraTech", "AI Labs"],
    "Skills": [
        "Excel SQL Python",
        "Python ML Statistics",
        "Excel SQL PowerBI",
        "Python SQL Spark",
        "Python ML DeepLearning",
    ],
}


def print_job_postings(data):
    """Print each job posting in a readable format."""
    print("Job Postings:")
    for job_id, role, company, skills in zip(
        data["Job_ID"], data["Role"], data["Company"], data["Skills"]
    ):
        print(f"ID: {job_id} | Role: {role} | Company: {company} | Skills: {skills}")


def add_job_posting(data):
    """Interactively add a new job posting with an auto-incremented ID."""
    job_id = max(data["Job_ID"]) + 1
    role = input("Enter the Role: ").strip()
    company = input("Enter the Company: ").strip()
    skills = input("Enter the Skills: ").strip()

    data["Job_ID"].append(job_id)
    data["Role"].append(role)
    data["Company"].append(company)
    data["Skills"].append(skills)

    print(f"Job posting added with ID {job_id}.")


def clean_skills(data):
    """Normalize skill text to lowercase and single-space formatting."""
    for i, skills in enumerate(data["Skills"]):
        skills = skills.lower().replace(",", " ")
        skills = " ".join(skills.split())
        data["Skills"][i] = skills


def extract_skill_frequency(data):
    """Return all skill tokens and their frequency counts."""
    all_skills = []

    for skill_string in data["Skills"]:
        all_skills.extend(skill_string.split())

    skill_count = Counter(all_skills)
    return all_skills, skill_count


def print_skill_frequency(skill_count, limit=None):
    """Print skills by frequency."""
    print("\nTop skills by frequency:")
    skills_to_print = skill_count.most_common(limit)
    for skill, count in skills_to_print:
        print(f"{skill}: {count}")


def show_basic_statistics(data, all_skills):
    """Display basic job and skill statistics."""
    total_jobs = len(data["Job_ID"])
    unique_skills = sorted(set(all_skills))

    python_roles = [
        role
        for role, skills in zip(data["Role"], data["Skills"])
        if "python" in skills.split()
    ]

    print(f"\nTotal number of job postings: {total_jobs}")
    print(f"Number of unique skills: {len(unique_skills)}")
    print(f"Unique skills: {unique_skills}")
    print(f"Roles mentioning Python: {', '.join(python_roles)}")


def find_jobs_by_skill(data, skill_query):
    """Return (Job_ID, Role, Company) for postings containing a skill token."""
    skill_query = skill_query.lower().strip()

    matching_jobs = []
    for job_id, role, company, skills in zip(
        data["Job_ID"], data["Role"], data["Company"], data["Skills"]
    ):
        if skill_query in skills.split():
            matching_jobs.append((job_id, role, company))

    return matching_jobs


def filter_frequent_skills(skill_count, minimum_frequency=2):
    """Use dictionary comprehension and lambda/filter to keep frequent skills."""
    frequent_counts = {
        skill: count
        for skill, count in skill_count.items()
        if count >= minimum_frequency
    }

    top_skills = list(
        filter(lambda skill: frequent_counts[skill] >= minimum_frequency, frequent_counts)
    )

    return frequent_counts, top_skills


def save_to_csv(data, filename="job_skills.csv"):
    """Save job records to a CSV file."""
    with open(filename, "w", encoding="utf-8") as file:
        file.write("Job_ID,Role,Company,Skills\n")
        for job_id, role, company, skills in zip(
            data["Job_ID"], data["Role"], data["Company"], data["Skills"]
        ):
            # Quote fields so commas in text remain valid CSV.
            file.write(
                f'"{job_id}","{role}","{company}","{skills}"\n'
            )


def read_csv_file(filename="job_skills.csv"):
    """Read the saved CSV file with basic exception handling."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()

        for line in lines:
            print(line.strip())

    except FileNotFoundError:
        print("File not found.")
    else:
        print("File read successfully.")
    finally:
        print("File handling completed.")


def main():
    # 1. Print job postings.
    print_job_postings(job_data)

    # 2. Uncomment the next line to add a job interactively.
    # add_job_posting(job_data)

    # 3. Clean and normalize skills.
    clean_skills(job_data)

    # 4. Extract skills and calculate frequency.
    all_skills, skill_count = extract_skill_frequency(job_data)
    print_skill_frequency(skill_count, limit=5)

    # 5. Basic statistics and insights.
    show_basic_statistics(job_data, all_skills)

    # 6. Skill search examples.
    print("\nJobs containing 'sql':")
    print(find_jobs_by_skill(job_data, "sql"))

    print("\nJobs containing 'python':")
    print(find_jobs_by_skill(job_data, "python"))

    # 7. Lambda filtering and list/dictionary comprehension.
    frequent_counts, top_skills = filter_frequent_skills(skill_count)
    print("\nSkills with frequency >= 2:")
    print(frequent_counts)
    print("Filtered skill names:")
    print(top_skills)

    # 8. Unique skills in alphabetical order.
    print("\nUnique skills in alphabetical order:")
    print(sorted(set(all_skills)))

    # 9. Save and read cleaned data.
    save_to_csv(job_data)
    read_csv_file()


if __name__ == "__main__":
    main()
