
# Store item prices in a list
prices = [250, 400, 300, 200]

# Calculate the original total using a loop
total = 0

for price in prices:
    total += price

# Apply 10% discount if total is above 1000
if total > 1000:
    discount = total * 0.10
else:
    discount = 0

# Calculate the final amount
final_amount = total - discount

# Display the results
print("Original Total: ₹", total)
print("Discount: ₹", discount)
print("Final Amount: ₹", final_amount)
