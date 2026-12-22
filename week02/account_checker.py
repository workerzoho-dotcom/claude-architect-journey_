Username = input("What is your name?").strip().lower()
Password = input("Please type your Password")
Confirm_password = input("Please re-enter your Password")
Passwords_match = Password == Confirm_password
Password_policy = len(Password) >= 12
print("Hello", Username)
print(len(Password) >=12)
print(f"Username: {Username} | Password length: {len(Password)} | Policy met: {Password_policy} | Password Match: {Passwords_match}")
print(Username.replace(" ", "."))
