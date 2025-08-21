my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
chunk = len(my_list) // 3
result = [my_list[i:i+chunk][::-1] for i in range(0, len(my_list), chunk)]
print(result)  # [[3, 2, 1], [6, 5, 4], [9, 8, 7]]
