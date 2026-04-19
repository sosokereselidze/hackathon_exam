#10 sum of even numbers from 1 to 10
sum = 0
for i in range(1, 10):
    if i % 2 == 0:
        sum += i
print(sum)