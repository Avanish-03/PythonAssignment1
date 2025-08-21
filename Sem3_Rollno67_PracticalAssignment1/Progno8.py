my_list = [1, 2, 2, 3, 1, 4, 2]
count_dict = {}
for i in my_list:
    count_dict[i] = count_dict.get(i, 0) + 1
print(count_dict)  # {1: 2, 2: 3, 3: 1, 4: 1}
