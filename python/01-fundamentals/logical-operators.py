# Boolean Variables
is_logged_in = True
is_owner = False
is_admin = True
# is_banned = False
is_banned = True

# Permissions With Logical Operators
can_view_feed = is_logged_in and not is_banned
can_edit_post = is_logged_in and is_owner and not is_banned
can_delete_post = is_logged_in and (is_owner or is_admin) and not is_banned
can_access_admin = is_logged_in and is_admin and not is_banned

# Display Results
print(f"Can View Feed: {can_view_feed}")
print(f"Can Edit Post: {can_edit_post}")
print(f"Can Delete Post: {can_delete_post}")
print(f"Can Access Admin: {can_access_admin}")