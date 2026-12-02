# 1. შექმენით მთელი რიცხვების მინიმუმ 5 ელემენტიანი სია, გამოთვალეთ ყველა რიცხვის ჯამი და საშუალო, არ გამოიყენოთ ჩაშენებული ფუნქციები!

import random

low = random.randint(1, 50)
high = random.randint(low + 10, low + 100)

size = random.randint(5, 12)


numbers = []
i = 0
while i < size:
    numbers.append(random.randint(low, high))
    i += 1


total = 0
count = 0
for num in numbers:
    total += num
    count += 1

average = total / count

print("Range:", low, "to", high)
print("List:", numbers)
print("Sum:", total)
print("Average:", average)
total = 0
count = 0

