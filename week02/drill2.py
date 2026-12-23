Customer_name = input("What is your Comapany's Name").strip().upper()
City = input("Please confirm your City Name:").title().strip()
Email_id = input("Please provide a valid email address").strip()
Product_Name = input("Please provide details of your product").strip().upper()
Reconfirm_Product_name = input("Please reenter the product name").strip().upper()
Product_Match = Product_Name == Reconfirm_Product_name
print(len(Email_id))
print("Username:", Email_id.replace("@acme.com", ""))
print(f"Company: {Customer_name.upper()} | City: {City.title()} | Email length: {len(Email_id)} | Username: {Email_id.replace("@acme.com", "")} | Product Match: {Product_Match}")