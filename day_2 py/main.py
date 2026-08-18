print("welcome to the tip calculator")
total_bill = float(input("what was the total bill?\n"))
tip = float(input("How much tip will you like to give?, 10$, 12$ or 15$\n"))
add_up_the_bill_tip = total_bill + (total_bill * (tip / 100))
split_the_bill = int(input("how many people split the bill?"))
divine_both_bill = add_up_the_bill_tip / split_the_bill
print(f"Each person pays: {divine_both_bill}$")
