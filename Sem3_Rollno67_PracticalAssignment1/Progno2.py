previous = 0
for i in range(10):
    total = previous + i
    print(f"Current: {i}, Previous: {previous}, Sum: {total}")
    previous = i
# output -> Current: 9, Previous: 8, Sum: 17
