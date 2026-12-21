Name = input("What is the name of your City?")
Account_Number = 250
CSAT_score = 4.7
mfa_enabled = True
print("Hello", Name)
print("Account Number", int(Account_Number)+ 10)
print("CSAT Score", float(CSAT_score))
print("MFA Status", mfa_enabled)
print(type(Name))
print(type(CSAT_score))
print(type(mfa_enabled))
print(type(Account_Number))
print(f"I manage {Account_Number} from {Name.strip()}")