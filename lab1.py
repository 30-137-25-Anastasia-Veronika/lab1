import copy

#Задача1
a = 5
b = 5.5

print("Сумма:", a + b)
print("Разность:", a - b)
print("Произведение:", a * b)
print("Деление:", a / b)
print(type(a/b))

import math
r = 5
pi = math.pi
p = pi * (r**2)
ans = round(p, 2)
print(f"Площадь круга радиусом {r} равна {ans}")

#Задача2
text = " Hello, Python! "
s = text.strip()
print(s)
s2= s.replace("1", "?")
s3 =s2.upper()
print(s3)

#Задача3
numbers = [7, 2, 5]
numbers.append(4)
numbers.insert(1, 10)
numbers.extend([1, 1, 1])
numbers.remove(7)
last_element = numbers.pop()
numbers.sort()
numbers.reverse()
cnt = numbers.count(2)
index_1 = numbers.index(1)


c1 = numbers.copy()
c2 = copy.deepcopy(numbers)
numbers.clear()
print(id(c1))
print(id(c2))
print(c1)
print(c2)
print(numbers)

#Задача4
t = (1,2,3)
try:
    t[1] = 100
except TypeError as error:
    print ('ошибка', error)
t2 = t + (4,5)
count_3= t2.count(3)
print('кол-во вхождений 3 в t2:', count_3)
i4 = t2.index(4)
print('индекс элемента 4 в t2:',  i4)
print('исходный кортеж после всех операций', t)



#Задача5
values = [3,1,3,2,1,5,2]
unique_values = set(values)
print('множество',unique_values )
print('количество уникальных элеиентов', len(unique_values))
other = {2,4,5}
print ('', other)
print( 'пересечение', unique_values & other)
print('объединение', unique_values | other)
print('разность u-o',unique_values - other )
print('разность o-u',other -unique_values )


#Задача6
scores = {"Alice": 85, "Bob": 90}
scores["Charlie"] = 78
scores ["Bob"] = 95
print("Балл Bob (существующий):", scores.get("Bob", "не найден"))
print("Балл Dave (несуществующий):", scores.get("Dave", "не найден"))
scores.pop("Alice")
print(len(scores))
print(list(scores.keys()))
print(list(scores.values()))










