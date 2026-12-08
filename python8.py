print("PYTHON8")
'''
print("-----------------------------------------------------")
print("string formatting")
name= input("enter your name: ")
age= 32
city= "Pune"
print("My name is {}, age is {}, and city is {}".format(name, age, city))



print("-----------------------------------------------------")
print("fstring")
name = input("enter your name: ")
age = 32
city = "Pune"
print(f"My name is {name}, age is {age}, and city is {city}")

'''
print("---------------------------------------------------")
print("remove duplicate from string and show only unique characters: ")
s="aaaaaaaabbbbccccddddddddddddeeefgghhhh"
output=""
for char in s:
    if char not in output:
        output=output+char
print(output)


u='asasdasdasdasddssdascdffvfvcdsdxsdsdcdcdcdvvfvfsdd'
output=""
for char in u:
    if char not in output:
        output= output+char
print(output)

#remove space from string
p="data engineering for python"
output= ""
for char in p:
    if char != " ":
        output= output+char
print(output)

#for loop
print("for loop")
s= "python"
for i in s:
    print(i)

#while loop
print("while loop")
p="python"
i=0
while i<len(p):
    print(p[i])
    i = i+1


#if you have space in left and right of the string
#rstrip ---> remove right space
#lstrip ---> remove left space
#strip ---> combination of both right and left strip
s= "          python       "
print(s)
print(s.strip())
print(s.rstrip())
print(s.lstrip())


#write this without special character
# #python#for&data&engineering
print("---------------------------------------------------------")
print("below solved using special character in if statement")
s = "#python#for&data&engineering"
output= ""
for i in s:
    if i!="#" and i!="&":
        output= output+i
print(output)


#write this without special character
# #python#for&data&engineering
#solve this using ASCI value
print("---------------------------------------------------------")
print("below solved using is ASCI value")
s = "#p(yt)ho&n#for&data&engin@ee$ring"
output=""
for i in s:
    l= ord(i)
    if (l>=65 and l<=90): #lower
        output= output+i
    elif (l>=97 and l<=122): #upper
        output= output+i
print(output)


#above same problem will try to solve with the help of isalpha
print("---------------------------------------------------------")
print("below solved using is alpha")
k = "#p(yt)ho&n#for&data&engin@ee$ring"
output=""
for i in k:
    if i.isalpha():
        output=output+i
print(output)




print("---------------------------------------------------------")
print("Anagram string")
#Anagram string
#Anagram string means same lenght, same characters, only indexing is different
#check this 2 strings are Anagram or not
s= "aabc"
s1= "baca"
if len(s) != len(s1):
    print("Both strings are not Anagram")
if sorted(s)==sorted(s1):
    print("Both strings are Anagram")


#we have written sorted() to get hint to solve above strings are Anagram or not
#sorted()
#Ascending order
p= "ztrayhsavgdc"
print(sorted(p))

#sorted()
#Descending order
p= "ztrayhsavgdc"
print(sorted(p,reverse=True))



print("---------------------------------------------------------")
