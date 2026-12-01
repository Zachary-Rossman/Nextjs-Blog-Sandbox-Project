# Variables
PROFILE_HEADER = "=== Developer Profile ==="
PROFILE_UPDATE_HEADER = "=== Profile Update ==="
FIRST_NAME = "Zachary"
LAST_NAME = "Rossman"
current_skills = "Nextjs, React, JSX, MySql, Expressjs, MongoDB, Mongoose"
currently_learning = "Python"
future_language = 'SQL'
goal = "Learn Python and convert existing Blog project and DevConnect to Python"
completed_projects = 3
UPDATE_FOOTER = "Profile successfully updated!"

# Display Header
print(PROFILE_HEADER)
print()

# Info
print("First Name:", FIRST_NAME)
print("Last Name:", LAST_NAME)
print("Current Skills:", current_skills)
print("Currently Learning:", currently_learning)
print("Future Language:", future_language)
print("Goal:", goal)
print("Completed Projects:", completed_projects)
print()

# Updated Profile
currently_learning = "SQL"
future_language = "Python"

print(PROFILE_UPDATE_HEADER)
print()

print("Currently Learning:", currently_learning)
print("Future Language:", future_language)
print()

# Footer
print(UPDATE_FOOTER)