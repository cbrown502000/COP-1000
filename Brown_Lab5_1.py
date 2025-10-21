'''
Carson Brown
COP-1000
lab 5 part B
10-20-25
'''
print("Number   Cube")
print("-------------")

for x in range(1, 11):
    cube = x * x * x
    print(x, "      ", cube)

income = float(input("Enter your monthly income: "))

total_expenses = 0

expense = input("Enter an expense (press Enter to stop): ")

while expense != "":
    total_expenses = total_expenses + float(expense)
    expense = input("Enter another expense (press Enter to stop): ")

print("Your total expenses are:", total_expenses)

if total_expenses > income:
    print("You are over budget.")
elif total_expenses < income:
    print("You are under budget.")
else:
    print("You broke even.")


    
