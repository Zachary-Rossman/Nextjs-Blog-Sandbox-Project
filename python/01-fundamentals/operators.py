# Part A: Initial Data
published_posts = 27
total_likes = 135
total_comments = 54
followers = 80
following = 40
hours_programming = 125.5
completed_projects = 5
posts_per_page = 10

# Calculate Account Stats
total_interactions = total_likes + total_comments
average_likes_per_post = total_likes/published_posts
average_comments_per_post = total_comments/published_posts
average_interactions_per_post = total_interactions/published_posts
follower_to_following_ratio = followers/following
average_programming_hours_per_project = hours_programming/completed_projects
completed_pages_of_posts = published_posts//posts_per_page
remaining_posts = published_posts % completed_projects

# Display Profile
print("=== DevConnect Engagement Dashbaord ===")
print()

print("Published Posts:", published_posts)
print("Total Likes:", total_likes)
print("Total Comments:", total_comments)
print("Followers:", followers)
print("Following:", following)
print('Programming Hours:', hours_programming)
print("Completed Projects:", completed_projects)
print()

print("=== Account Statistics ===")
print()

print("Total Interactions:", total_interactions)
print("Average Likes Per Post:", average_likes_per_post)
print("Average Comments Per Post:", average_comments_per_post)
print("Average Interactions Per Post:", average_interactions_per_post)
print("Follower Ratio:", follower_to_following_ratio)
print("Average Hours Per Project:", average_programming_hours_per_project)
print("Completed Pages:", completed_pages_of_posts)
print("Remaining Posts:", remaining_posts)
print()

# User Activity
published_posts = published_posts + 1
total_likes = total_likes + 15
total_comments = total_comments + 6
followers = followers + 4
following = following - 2
completed_projects = completed_projects + 1
hours_programming = hours_programming + 6.5

print("=== Updated Account ===")
print()

print("Published Posts:", published_posts)
print("Total Likes:", total_likes)
print("Total Comments:", total_comments)
print("Followers:", followers)
print("Following:", following)
print("Programming Hours:", hours_programming)
print("Completed Projects:", completed_projects)
print()

print ("=== Updated Account Statistics ===")
print()

print("...")  