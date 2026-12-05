print('Week 1 - Code Quality Lab')


def calc(a, b, c=[]):
    x = 0
    for i in a:
        if (i > 10):
            x = x + i
        else:
            x = x - 1
    if b == True: print("Result is:", x)
    return x


data = [1, 5, 12, 20, 3]
result = calc(data, True)
print(result)

# Question 1: No, because everything is squashed together.
# The indention is only 1 space, while it should be 4 spaces.
# In line 10, there is two statements on one line while it should be in two separate lines.

# Question 2:No, they are not meaningful because it uses abbreviations ( calc) and single
# letters (a, b, x) and I don't know what they stand for.

# Question 3: No, because it doesn't follow code quality standards ,
# As, it is not easy to read and follow so it is not easy to debug it


# Task 3

# Add up big numbers and subtract 1 for small ones
def calculate_total(numbers, show_result):
    total = 0
    for number in numbers:
        if number > 10:
            total = total + number
        else:
            total = total - 1
    # Only print when show_result is True
    if show_result:
        print(f"Result is: {total}")
    return total


# Test the function with sample data
data = [1, 5, 12, 20, 3]
result = calculate_total(data, True)
print(result)


# Task 4:

def calculate_total(numbers, show_result):
 """
    For each number in the list, if the number is bigger than 10,
    add it to the total. If it is 10 or less, subtract 1 from the total.
    Then return the total.
    """
 total = 0
 for number in numbers:
  if number > 10:
   total = total + number
  else:
   total = total - 1  # small numbers count as a penalty
 if show_result:
  print(f"Result is: {total}")
 return total

# Task 5:
# I learned about code quality standards, such as
# 4-space indentation, adding comments and using clear names.
# I also learned how to make a project in PyCharm, and how to use
# Ctrl + Alt + L to tidy the code automatically.


# Ans: Because poor code is not easy to read, it might be difficult
# to find mistakes, and this can cause wrong results and wrong conclusions.