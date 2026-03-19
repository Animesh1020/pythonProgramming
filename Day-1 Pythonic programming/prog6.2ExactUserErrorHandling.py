def addNumbers(number1: int, number2: int) -> int:
    return number1 + number2

while True:
    try:
        totalSum = int(input("Enter value for Total Sum: "))
        bonusPoints = int(input("Enter value for Bonus Points: "))
        break
    except ValueError:
        print("Invalid input! Please enter numbers only.")

print(f"Data Type of totalSum is {type(totalSum)} and bonusPoints is {type(bonusPoints)}")

finalScore = addNumbers(totalSum, bonusPoints)

print(f"Final Score is {finalScore}")