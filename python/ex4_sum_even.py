numbers = [3, 10, 7, 4, 12, 8]
total = 0

for n in numbers:
    if n % 2 == 0:  # 짝수만 더함
        total += n

print("짝수의 합은:", total)

