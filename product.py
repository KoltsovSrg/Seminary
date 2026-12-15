name = "клавиатура Logitech K120"
article = "KB-101"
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
print(f"Товар {name}, артикул {article}, остаток {quanity} шт")
print(f"Цена со скидкой: {discounted_price} тенге")
print(f"До полной полки не хватает {(SHELF_CAPACITY - quanity)} шт")
print(f"""Товар: {name} 
Aртикул: {article}
Остаток {quanity}
В наличии: {is_available}""")

