
# my_list = [1, 2, 3, 4, 5]
# addtion = 0

# for number in my_list:
#     print(number)
#     addtion += number

# print(addtion)

for index, number in enumerate(list(range(100))):   # enumerate da un indice a toda la lista
    print(index, number*2)
