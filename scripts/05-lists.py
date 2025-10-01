# Mutables: podemos cambiar los valores de la lista
list_numbers = [1, 2, 3, 2, 4, 5, 2, 2, 2, 2]
list_letters = ['a', 'b', 'c']
list_mix = [2, 'z', True, [1, 2, 3], 5.5]

shopping_cart = ["Laptop", "Silla Gamer", "Café"]

print(type(list_mix))   # type te da el tipo de varialbe

# Métodos

# append: Agrega al final de la lista nuevo elemento
print(list_numbers)
list_numbers.append(100)
list_numbers.append(200)
print(list_numbers)

# remove: busca en la lista y elimina el valor dado
list_numbers.remove(4)
list_numbers.remove(100)
print(list_numbers)

# count
print(list_numbers.count(2))

# .copy()
# .sort()
