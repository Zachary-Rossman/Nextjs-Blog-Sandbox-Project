# Sets For Practicing
my_skills = {"React", "Next.js", "JavaScript", "Python"}
other_skills = {"Python", "SQL", "JavaScript", "Django"}

# Manipulate Sets
my_skills.add("SQL")
other_skills.remove("Django")

shared_skills = my_skills.intersection(other_skills)
all_skills = my_skills.union(other_skills)
my_skills_that_you_dont_have = my_skills.difference(other_skills)

# Output Sets
print(f"Shared Skills: {shared_skills}")
print(f"All Skills: {all_skills}")
print(f"Unique My Skills: {my_skills_that_you_dont_have}")
print(f"Total Shared Skills {len(shared_skills)}")
