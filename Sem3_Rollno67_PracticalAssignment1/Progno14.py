def primes_in_range(start, end):
    for num in range(start, end+1):
        if num > 1:
            for i in range(2, num):
                if num % i == 0:
                    break
            else:
                print(num, end=" ")

primes_in_range(10, 30)  # 11 13 17 19 23 29
