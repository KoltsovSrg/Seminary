DISCOUNT = 0.15
SHELF_CAPACITY = 30

def show_menu() -> None:
    print("1.Найти товар")
    print("2.Список товаров")
    print("3.Выход")

show_menu()
show_menu()

def greet_user(name):
    print(f"Здравствуйте, {name}! Добро пожаловать в Inventory API")

greet_user("Сергей")
greet_user("Ерасыл")
greet_user("Анель")

def print_product(name, sku, quantity, supplier = "не указан"):
    print(f"Товар {name}, артикул {sku}, остаток {quantity} шт., {supplier}")

print_product("Клавиатура Logitech K120", "KB-101", 12, "Logitech")
print_product("Клавиатура Logitech K120", "KB-101", 12,)
print_product("Мышь Logitech M185", "MS-202", 0)
print_product("Кабель HDMI 2 м", "HDMI-303", 7)
print_product(quantity=7, supplier="Alser", sku="HDMI-303", name="Кабель HDMI 2 м")

def calculate_discount(price: float) -> float:
    return price * (1 - DISCOUNT)

result = calculate_discount(5000)
print(result)

def get_full_name(name, sku: str) -> str:
    return f"{name} - {sku}"

print(get_full_name("Клавиатура Logitech K120", "KB-101"))

product = get_full_name("Клавиатура Logitech K120", "KB-101")
print(f"Выбран товар: {product}")
print(get_full_name("Клавиатура Logitech K120", "KB-101").upper())

def get_missing(quantity: int) ->int:
    return SHELF_CAPACITY - quantity

print(get_missing(8))
print(get_missing(12) + get_missing(7))

def broken(price):
    print(price * 2)

x = broken(100)
print(x)

def format_price(price, currency = "тенге"):
    return f"{price} {currency}"

print(format_price(12490))           # 12490 тенге
print(format_price(85, "долларов"))