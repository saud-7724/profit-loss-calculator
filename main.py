print("================================")
print("   PROFIT AND LOSS CALCULATOR")
print("================================")

# Enter business information
business_name = input("Enter business name: ")

# Enter financial information
revenue = float(input("Enter total revenue (SAR): "))
expenses = float(input("Enter total expenses (SAR): "))

# Calculate net profit or loss
net_profit = revenue - expenses

# Display financial results
print("\n========== RESULTS ==========")
print("Business Name:", business_name)
print("Total Revenue:", revenue, "SAR")
print("Total Expenses:", expenses, "SAR")
print("Net Profit/Loss:", net_profit, "SAR")

# Check business financial status
if net_profit > 0:
    print("Status: PROFIT")
elif net_profit < 0:
    print("Status: LOSS")
else:
    print("Status: BREAK-EVEN")

print("=============================")
print("Thank you for using our program!")