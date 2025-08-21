def check_list(nums):
    return nums[0] == nums[-1]

print(check_list([10, 20, 30, 10]))  # True
print(check_list([10, 20, 30, 40]))  # False
