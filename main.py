# #1-misol
# my_tuple = (5, 10, 15, 20)
#
# print(f"Tuple uzinligi: {len(my_tuple)}")
# print("Uchinchi element:", my_tuple[2])
# print("15 bormi?:", 15 in my_tuple)

#2-misol
colors = ('red', 'blue', 'green')

colors = list(colors)
print(colors)

colors.append('yellow')
print(colors)

colors.remove('blue')
print(colors)

#3-misol
numbers = (3, 7, 2, 9, 4)

a = sum(numbers)
print(a)

if a % 2 == 0 :
    print("Yig'indi:", a)
    print("Yig'indi juft son.")
else:
    print("Yig'indi:", a)
    print("Yig'indi toq son.")

#4-misol
items = (1, 2, 2, 3, 3, 4, 1)

items = list(items)
print(items)

items.sort()
print(items)

#5-misol
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)

new_tuple = tuple1 + tuple2
print(new_tuple)

a = sum(new_tuple)
print(a)

last_element = new_tuple[-1]
print(last_element)

#6-misol
values = (12, 5, 8, 19, 3, 15)

a = max(values)
b = min(values)

c = a - b
print(values)

#7-misol
words = ('apple', 'banana', 'cherry', 'date')

new_words = words[::-1]
print(new_words)

print("Yangi tuple:", new_words)
print("Birinchi element:", new_words[0])
print("Oxirgi element:", new_words[-1])

#8-misol
data = (10, 20, 30, 40, 50)

if 30 in data:
    print("30 mavjud")

    print("Indeksi:", data.index(30))
else:
    print("Element topilmadi")

#9-misol
nums = (1, 2, 3, 4, 5, 6, 7, 8)

juft_sonlar = tuple(a for a in nums if a % 2 == 0)
print(juft_sonlar)

soni = len(juft_sonlar)
print(soni)

#11-misol
fruits = ('apple', 'kiwi', 'banana', 'peach')

fruits = list(fruits)
print(fruits)

fruits.sort()
print(a)

yangi_tuple = fruits
print(yangi_tuple)


