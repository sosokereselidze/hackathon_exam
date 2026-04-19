#1 sum of two numbers
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
sum = num1 + num2
print("The sum of the two numbers is:", sum)

#2 multiple of two numbers
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
multiple = num1 * num2
print("The multiple of the two numbers is:", multiple)

#3 check eveon or odd
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")

#4 boolean AND operator
a = True
b = False
result = a and b
print(result)

#5 logical OR operator
a = True
b = False
result = a or b
print(result)

#6 number comparison
a = int(input("Enter a number: "))
b = int(input("Enter a number: "))
if a > b:
    print(True)
else:
    print(False)

#7 range sum with for loop
sum = 0
for i in range(0, 7):
    sum += i
print(sum)

#8 while loop counter
i = 1
while (i < 5):
    i += 1
    print(i)

#9check if number is  positive

num = int(input("Enter a number: "))
if num > 0:
    print(True)
else:
    print(False)

#10 sum of even numbers from 1 to 10
sum = 0
for i in range(1, 10):
    if i % 2 == 0:
        sum += i
print(sum)


# EXTRA


#1 list length
list = [1, 2, 3, 4, 5]
result = len(list)
print(result)

#2 find the largest numbers in a list
list = [1, 2, 3, 4, 5]
result = max(list)
print(result)

#3 check if a list caontains a value
list = [1, 2, 3, 4, 5]
result = 3 in list
print(result)

#4 find the maximum of two numbers
def max_of_two(a, b):
    if a > b:
        return a
    else:
        return b
print(max_of_two(1, 2))

#5 repeat a word multiple times
def repeat_word(word, times):
    return word * times
print(repeat_word("hello", 3))


#6 reverse a string
def reverse_string(string):
    return string[::-1]
print(reverse_string("hello"))


#7 bmi (body mass index) calculator
def bmi(weight, height):
    return weight / (height * height)
print(bmi(70, 1.75))





#BOSS 


#1 rock paper scissors
def rock_paper_scissors(player1, player2):
    if player1 == player2:
        return "Draw"
    elif player1 == "rock" and player2 == "scissors":
        return "Player 1 wins"
    elif player1 == "paper" and player2 == "rock":
        return "Player 1 wins"
    elif player1 == "scissors" and player2 == "paper":
        return "Player 1 wins"
    else:
        return "Player 2 wins"
print(rock_paper_scissors("rock", "scissors"))


#2 count vowels 
def count_vowels(string):
    vowels = "aeiou"
    count = 0
    for char in string:
        if char in vowels:
            count += 1
    return count
print(count_vowels("hello"))



#3 password strength checker








#4 nested list maximum finder
def nested_list_max(list):
    max = 0
    for i in list:
        if type(i) == list:
            for j in i:
                if j > max:
                    max = j
        else:
            if i > max:
                max = i
    return max
print(nested_list_max([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))




