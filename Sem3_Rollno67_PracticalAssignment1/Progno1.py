def product_or_sum(a, b):
    product = a * b
    if product > 1000:
        return a + b
    else:
        return product

print(product_or_sum(20, 30))  # 600
print(product_or_sum(40, 30))  # 70
