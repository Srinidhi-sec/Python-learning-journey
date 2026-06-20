# Summary Quiz Questions - Python Loops Practice

# Question 2: Print odd numbers from 0 to 10 using while loop
x = 1
while x < 11:
    if x % 2 != 0:
        print(x)
    x += 1

# Question 3: Extract part before @ in email using break
not_it = ""
for ch in "john.smith@pythoninstitute.org":
    if ch != "@":
        not_it += ch
    if ch == "@":
        print(not_it)
        break

# Question 4: Replace 0 with x using continue
for digit in "0165031806510":
    if digit == "0":
        print("x", end="")
    else:
        print(digit, end="")
