#Create a list of your last 10 expenses as tuples: `(item, budgeted_amount, actual_amount)`.
#  Calculate total overspend, total underspend, the worst over-budget item by percentage, and your 
# overall budget efficiency. Print a formatted spending report in neat columns.
expenses = [
    ("Phone", 300000, 360000),
    ("Sanitary pads", 16000, 18300),
    ("Laptop stand", 5000, 8000),
    ("Marker", 1000, 1250),
    ("Blouse", 3000, 9200),
    ("Sneakers", 14000, 18200),
    ("Solar Generator", 450000, 980000),
    ("Study Bible", 4000, 13000),
    ("Mic", 13000, 6500),           # Was item 8 duplicate
    ("Bag", 12000, 7500),
    ("Gaming Chair", 200000, 130000) # You had 130,0000, assumed 130000
]

#Calculate totals using loops and conditions
total_budgeted = 0
total_actual = 0
total_overspend = 0
total_underspend = 0
worst_over_pct = 0
worst_over_item = ""

for item, budgeted, actual in expenses:
    total_budgeted += budgeted
    total_actual += actual
    
    difference = actual - budgeted
    
    if difference > 0:  # Overspent
        total_overspend += difference
    elif difference < 0:  # Underspent
        total_underspend += -difference  # Make it positive
    
    # Calculate % over budget for this item
    if budgeted > 0: 
        pct_over = (difference / budgeted) * 100
        if pct_over > worst_over_pct:
            worst_over_pct = pct_over
            worst_over_item = item

#Overall budget efficiency = budgeted / actual * 100
budget_efficiency = (total_budgeted / total_actual * 100) if total_actual!= 0 else 0

# Step 4: Print formatted spending report
print(f"{'BUDGET VS REALITY REPORT':^70}")
print(f"{'Item':<18} {'Budgeted':>12} {'Actual':>12} {'Variance':>12} {'% Diff':>10}")

for item, budgeted, actual in expenses:
    variance = actual - budgeted
    pct_diff = (variance / budgeted * 100) if budgeted!= 0 else 0
    sign = "+" if variance >= 0 else ""
    print(f"{item:<18} ₦{budgeted:>11,} ₦{actual:>11,} ₦{variance:>11,} {sign}{pct_diff:>8.1f}%")
net_diff = total_actual - total_budgeted
print(f"{'TOTALS':<18} ₦{total_budgeted:>11,} ₦{total_actual:>11,} ₦{net_diff:>11,}")
print(f"Total Overspend:        ₦{total_overspend:,}")
print(f"Total Underspend:       ₦{total_underspend:,}")
print(f"Worst Over-budget Item: {worst_over_item} at +{worst_over_pct:.1f}%")
print(f"Overall Budget Efficiency: {budget_efficiency:.1f}%")
print("Note: Efficiency < 100% means you spent more than budgeted overall")