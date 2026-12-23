License_No = int(input("Count?"))
Cost_PU = 1200
Pack_Size = 50
Discount = 50000
Total_Cost_A = License_No * Cost_PU
Total_Cost_B = License_No * Cost_PU - Discount
Cost_PU_D = round(Total_Cost_B / License_No, 2)
Dis_P = round((Discount / Total_Cost_A) * 100, 2) 
Full_packs = License_No // Pack_Size
Left_Over = License_No % Pack_Size
print(f"Total Cost of ownership: {Total_Cost_A:,} | Total Cost of Ownership After Discount: {Total_Cost_B:,} | Cost Per License After Discount {Cost_PU_D:,} | Discount Percentage: {Dis_P} | No of Packs: {Full_packs} | Remaining License: {Left_Over}")