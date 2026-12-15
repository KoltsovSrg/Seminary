barcode = "487-0213-9045-1"
name = "Клавиатура"
print(barcode[0:3])
print(barcode[4:])
print(name[::-1])

short_name = name[:4]
print(name)
print(short_name)

raw_name = "   беспроводная мышь   "
clean_name = raw_name.strip()

print(clean_name)
print(clean_name.capitalize())
print(len(clean_name))
print(len(raw_name))

print(barcode.replace("-", ""))
print(barcode.startswith("487"))
