# List For Practice
skills = ["React", "Next.js", "MongoDB", "JavaScript"]

# Modifications To List
skills.append("Python")
skills.insert(1, "Typescript")
skills.remove("MongoDB")
skills[-2] = "SQL"

# Define Values To Output
sorted_skills = sorted(skills)
first_skill = skills[0]
last_skill = skills[-1]
total_skills = len(skills)
has_python = "Python" in skills

# Output Skills
print(f"Skills: {skills}")
print(f"First Skill: {first_skill}")
print(f"Last Skill: {last_skill}")
print(f"Total Skills: {total_skills}")
print()

# Conditional For Python
if not has_python:
    print("Python not found in your skills list.")
else:
    print("Python is in your skills list.")