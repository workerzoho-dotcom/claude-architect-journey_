Customer_name = input("What is your name?")
License_count = int(input("What is your License Count?"))
Mfa_enabled = License_count >= 100
New_sales = 20
city = "Chennai"
print(len(city))
print(f"{Customer_name.upper()} has {License_count} licenses. Next year with {New_sales} more: {int(License_count)+ int(New_sales)}. MFA: {Mfa_enabled}")