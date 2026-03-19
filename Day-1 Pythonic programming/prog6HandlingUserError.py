try:
    totalSum = int(input("Enter value for Total Sum: "))
    bonusPoints = int(input("Enter value for Bonus Points: "))

    finalScore = totalSum + bonusPoints
    print(f"Final Score is {finalScore}")

except ValueError:
    print("Try Again and Enter a Proper Value")