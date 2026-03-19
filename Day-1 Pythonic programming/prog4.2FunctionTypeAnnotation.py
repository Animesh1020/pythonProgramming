# Function with type annotations
def add(number1: int, number2: int) -> int:
    return number1 + number2

totalSum: int = 10
bonusPoints: int = 20

finalScore = add(totalSum, bonusPoints)

print(f"Data Type of totalSum is {type(totalSum)} and bonusPoints is {type(bonusPoints)}")
print(f"Final Score is {finalScore}")