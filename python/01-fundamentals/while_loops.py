correct_username = "developer"
correct_password = "test1234"
failed_attempts = 0
max_attempts = 3

while failed_attempts < max_attempts:
    input_username = input("Input username: ")
    input_password = input("Input password: ")
    if input_password != correct_password or input_username != correct_username:
        failed_attempts += 1
        print(f"Invalid credentials. Attempts remaining: {max_attempts - failed_attempts}")
        if(failed_attempts == max_attempts):
            print("Account locked.")
    else:
        print("Success!")
        break
