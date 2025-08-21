numbers = [10, 25, 45, 120, 160, 200]
for num in numbers:
    if num > 150:
        break
    if num % 5 == 0:
        print(num)
# Output -> 10, 25, 45, 120
