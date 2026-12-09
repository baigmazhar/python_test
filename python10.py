'''
#we can compare two lists
l1= [10,20,30]
l2= [40,50,60]
print(l1==l2)   #False
print(l1!=l2)   #True
print(l1>l2)    #False
print(l1<l2)    #True



#membership operator
#in
#not in
l1= [10,20,30]
n=10
print(n in l1)  #True
print(n not in l1)  #False



#remove all elements from list #clear()
l= [10,20,30]
print(l)
l.clear()
print(l)


#nested list means list inside list
#we can call it as outer list and inner list
l= [10,20,30,[1,2,3],60]
print(l[3])     #[1, 2, 3]
print(l[4])     #60
print(l[3][0])  #1
print(l[3][1])  #2
print(l[3][2])  #3
'''

#list comprehension means compact way to create list object
#list comprehension
k=[]
for i in range(0, 10):
    if i%2==0:
        k.append(i)
print(k)


#list comprehension means compact way to create list object
#syntax of list comprehension
#           l=[expression for i in range(1, 11) if condiction ]
#now will try to do above code using list comprehension
print("list comprehension output")
l=[i for i in range(1, 11)]
print(l)


print("list comprehension output")
l=[i for i in range(1, 11) if i%2==0]
print(l)


#will see list related questions
#what is vowels = a,e,i,o,u
#count number of vowels
str="python"
count=0
for i in str:
    if i=="a" or i=="e" or i=="i" or i=="o" or i=="u":
        count=count+1
print("count of vowels in above string: ",count)



str1="pythoni"
count=0
l=["a","e","i","o","u","A","E","I","O","U"]
for i in str1:
    if i in l:
        count=count+1
print("count of vowels in above string: ",count)


st="aaaaabbbbccccddddeeeefffffggggggghh"
output=""
for i in st:
    if i not in output:
        output=output+i
print(output)


s="aaaaaaaabbbbccccddddddddddddeeefgghhhhiiiiijjjjkkklmnnnnooppqqq"
output=""
for char in s:
    if char not in output:
        output=output+char
print(output)


#getting output in list
st="aaaaabbbbccccddddeeeefffffggggggghh"
l=[]
for i in st:
    if i not in l:
        l.append(i)
output="".join(l)       #convert list as l to string as output
print(l)
print(output)


