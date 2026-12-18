# Write a Python program that:
# 1. Processes a maximum of 7 employees.
# 2. Asks for each employee's monthly sales figure.
# 3. If the saotles figure is -1, immediately stops processing further employees using break.
# 4. If the sales figure is 0, skips that employee using continue (zero sales should not be included in the performance assessment).
# 5. If sales are below ₹50,000, classify the employee as "Below target".
# 6. If sales are ₹50,000 or more, classify the employee as "Target achieved" and increment an appropriate counter.
# 7. At the end, display:
#   - Total employees who achieved their target.
#   - Total employees below target.
#   - Total employees whose sales were zero.
# Concepts you can use
# - Variables and data types
# - input() and type conversion
# - if/elif/else
# - Comparison operators (==, >=, <)
# - for and range()
# - Counters and accumulators
# - Boolean flags (if useful)
# - break
# - continue

counter_0 = 0
counter_49k = 0
counter_50k = 0

for employee in range(1, 8):
    sales_input = int(
        input(f"Please enter your monthly sales figure Employee{employee}: ")
    )

    if sales_input == -1:
        break
    elif sales_input == 0:
        counter_0 += 1
        continue
    elif sales_input < 50000:
        # print("Below Target")
        counter_49k += 1
    elif sales_input >= 50000:
        # print("Target achieved")
        counter_50k += 1

print(f"Total employees who achieved their target: {counter_50k}")
print(f"Total employees below target: {counter_49k}")
print(f"Total employees whose sales were zero: {counter_0}")
