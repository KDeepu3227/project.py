"""Text based login system"
"
user = {}

def Display_menu():
    print("\n--- Login System ---")
    print("1. Register")
    print("2. Login")
    print("3. Change Password")
    print("4. Exit")
    return input("Choose an option (1-4): ")

def register_user():
    username = input("Enter a username: ")
    if username in user:
        print("Username already exists! Please choose a different username.")
    else:
        password = input("Enter a password: ")
        user[username] = password
        print(f"User '{username}' registered successfully!")

def login_user():
    username = input("Enter your username: ")
    if username in user:
        password = input("Enter your password: ")
        if user[username] == password:
            print(f"Welcome, {username}! You are successfully logged in.")
        else:
            print("Incorrect password! Please try again.")
    else:
        print("User not found! Please register first.")

def change_password():
    username = input("Enter your username: ")
    if username in user:
        old_password = input("Enter your current password: ")
        if user[username] == old_password:
            new_password = input("Enter your new password: ")
            user[username] = new_password
            print("Password changed successfully!")
        else:
            print("Current password is incorrect! Please try again.")
    else:
        print("Username not found! Please register first.")
while True:
    choice = Display_menu()
    if choice == "1":
        register_user()
    elif choice == "2":
        login_user()
    elif choice == "3":
        change_password()
    elif choice == "4":
        print("Exiting the login system. Goodbye!")
        break
    else:
        print("Invalid choice! Please choose a valid option.")
"output
--- Login System ---
1. Register
2. Login
3. Change Password
4. Exit
Choose an option (1-4): 1
Enter a username: Deepika
Enter a password: Deepu@1703
User 'Deepika' registered successfully!

--- Login System ---
1. Register
2. Login
3. Change Password
4. Exit
Choose an option (1-4): 2
Enter your username: Deepika
Enter your password: Deepu@1703
Welcome, Deepika! You are successfully logged in.

--- Login System ---
1. Register
2. Login
3. Change Password
4. Exit
Choose an option (1-4): 4
Exiting the login system. Goodbye!
"""
