Name = input("What's your Name")
Role = ("Technical Consultant")
Age = 31
Rating  = 90.5
is_active = False
print(f"Hello, {Name}")
print("Role: " + Role)
print("Age:", Age)
print("Score:", str(Rating))
print("Active: ", is_active)
print(f"{Name.strip()} is a {Role.upper()} aged {Age} who is rated {Rating} and is {is_active}")
