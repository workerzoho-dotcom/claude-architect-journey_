First_name = input("Please enter your first name").strip()
Last_name = input("Please enter your last name").strip()
Display_name= First_name + " " + Last_name
User_name = First_name.lower() + "." + Last_name.lower()
Email_id = User_name + "@zoho.com"
print(f"Name: {Display_name.title()} | Username: {User_name} | Email: {Email_id} | Email length: {len(Email_id)}")