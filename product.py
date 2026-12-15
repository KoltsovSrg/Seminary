name = "клавиатура Logitech K120"
quanity = 12
price = 12490.0
is_available = True

print(type(name))
print(type(quanity))
print(type(price))
print(type(is_available))

SHELF_CAPACITY = 30
missing = SHELF_CAPACITY - quanity
print(missing)
print(str(price) + " тенге")

DISCOUNT = 0.15
discounted_price = price * (1 - DISCOUNT)
print(discounted_price)