def addNumbers(number1, number2):
    return number1 + number2 

totalSum = input("Enter value for Total Sum: ")
bonusPoints = input("Enter value for Bonus Points: ")

print(f"Data Type of totalSum is {type(totalSum)} and bonusPoints is {type(bonusPoints)}")

totalSum = int(totalSum)
bonusPoints = int(bonusPoints)

finalScore = addNumbers(totalSum, bonusPoints)

print(f"Final Score is {finalScore}")