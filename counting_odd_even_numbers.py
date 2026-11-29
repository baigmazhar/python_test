'''
Problem: Count how many odd numbers exist.
'''
numbers = [10, 15, 20, 25, 30]
count = 0
for num in numbers:
  if num%2==1:
    count = count + 1
print("Printing Odd numbers count: ", count)
print(count)

'''
Problem: Count how many even numbers exist.
'''
numbers = [10, 15, 20, 25, 30]
count = 0
for num in numbers:
  if num%2==0:
    count = count + 1
print("Printing Even numbers count: ", count)
print(count)


