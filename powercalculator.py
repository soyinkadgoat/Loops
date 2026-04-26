number = int(input("Enter the number: "))
power = int(input("To the power of: "))

answer = 1

for i in range(0, power + 1):
    answer = answer * number
print(answer)