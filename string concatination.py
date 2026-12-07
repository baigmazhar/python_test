from itertools import count

string1="python"
string2="java"
string3="are"
string4="languages"
result=string1+string2+string3+string4
print(result)
print(len(string1))
print(len(string3))

#find length by using logic
count=0
for i in string1:
    count = count+1
print("count of string1 is ",count)


#string comparison
#check both string are equal or not
name1= "Mazhar"
name2= "Azhar"
if name1==name2:
    print("both strings are same")
else:
    print("both strings are different")


#membership operator like in or
#means this string is member or not
l="laptop"
k="o"
if k in l:
    print("yes")
else:
    print("no")

#membership operator like in or
#means this string is member or not
#this will give TRUE or FALSE
#in
l="laptop"
k="t"
print(k in l)

#membership operator like in or
#means this string is member or not
#this will give TRUE or FALSE
#not in
l="laptop"
k="t"
print(k not in l)


#find
j= "joker"
print(j.find("k"))      #it will return index of that specific alphabet

#index
a= "apple"
z= a.index("p")     #it will return index of that specific alphabet
print(z)

#count
j="java"
print(j.count("a"))

#lenght
d= "django"
print(len(d))

















