# What is loop?
# A loop is used to repeat a block of code multiple times 
# Times until a condition is met.

#Types of Loops in Python
# 1. For Loop
# Used when we know how many times we want to report.

# Syntax:
#for variable in sequence:
#       # code

# range() function is commonly used to generate a sequence of numbers.

# range comes with 3 parameters:
# 1. start (inclusive)
# 2. stop (exclusive)
# 3. step (optional, default is 1)

# range (start, stop-1, step)

#Example:
for i in range(1,6):
    print(i)

#key points: 1.




# 2. While Loop 
# Used when we repeat untill a condition becomes false.

# Syntax : 
# while condition:
#    #code

#Example:
i = 1
while i <= 5:
    print(i)
    i += 1




#Loop control statement

# 1. break
# Stops the loop immidietly

#Example:
for i in range(1,6):
    if i == 3:
        break
    print(i)

#output: 1 2

# 2. Continue
# skip current iteration

for i in range(1,6):
    if i == 3:
        continue
    print(i)

#output : 1 2 4 5

# 3. Pass 
# Does nothing (placeholder)

for i in range(5):
    pass 

# *-------------------------------------------TASK----------------------------------------------*

# Task 1: Print numbers from 1 to 10 using for loop

for i in range(1,11):
    print(i)




# Task 2: Print even numbers from 1 to 20.

for i in range(1, 21):
    if i % 2 == 0:
        print(i)





#Task 3: Print odd numbers from 1 to 15.

for i in range(1, 16):
    if i % 2 != 0:
        print(i)





# Task 4: print each character of the string

text = "Python"

for ch in text:
    print(ch)




# Task 5: print all items in list

list = ["Data", "Science", "AI"]

for item in list:
    print(item)





# Task 6: Find the sum of numbers from 1 to 10. 

sum = 0

for i in range(1, 11):
    sum = sum + i

print("Sum =", sum)


# Task 7: Print multiplication table of 5


for i in range(1, 11):
    print("5 x", i, "=", 5 * i)


# Task 8: Count how many vowels are in a string 

# Example string
text = "education"

count = 0

for ch in text:
    if ch.lower() in ['a', 'e', 'i', 'o', 'u']:
        count += 1

print("Vowels =", count)


# Task 9 :  print number in reverse order from 10 to 1.

for i in range(10, 0, -1):
    print(i)


# Task 10 : Square of numbers from 1 to 5.

for i in range(1, 6):
    print("Square of", i, "=", i * i)

# Task 11: 