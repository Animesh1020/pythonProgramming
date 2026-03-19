import time
start = time.time()
a = int(input("Enter the 1st value: "))
b = int(input("Enter the 2nd value"))
sum = a+b
print("Sum:", sum)
end = time.time()
print("Execution Time:", end - start, "seconds")