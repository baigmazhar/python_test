print("LIST")
#if we want to represent group of individual object as a single entity
#In list duplicates are allowed
#heterogeneous objects are allowed means all datatypes allowed means string, int, float, boolean
#We can define list by [] bracket
#We can keep multiple object by , separated
#List supports both +ve and -ve indexes
    #Forward direction means +ve index means left to right
    #Backward direction means -index means right to left
#List is mutable in nature means once you create list we can modify/change that list
#List indexing starts from 0
#List supports slicing
#We can define list by list keyword

'''

l=[]    #empty list


o=["python", 1,5, True, 3.5, False]
print(o)
print(type(o))


#We can access list elements by indexing
o=["python", 1,5, True, 3.5, False]
print(o[0])     #positive index
print(o[3])     #positive index
print(o[-1])    #negative index
print(o[-2])    #negative index


#List mutable in nature
#here we are modifying the list
o=["python", 1,5, True, 3.5, False]
print("old list", o)
o[0]="scala"
o[2]=5.5
print("new list", o)     #list modified


#List supports slicing [start, end, step]
o=["python", 1,5, True, 3.5, False]
print(o[0:2])
print(o[::-1])      #reverse slicing


l= [1,2,3,4,5]
k=len(l)    #length always starts from 1
print(k)


#for loop applied on list
l= [1,2,3,4,5]
for i in l:
    print(i)


#range start from 0
for i in range(5):  #0 to 4
    print(i)


# #using range()
l= [1,2,3,4,5]
for i in range(0, len(l)):     #as we are using range() so it gives index not element
    print(l[i])                #if we want to pass element will have to provide l[i]


#we can get elements using slicing also
l= [1,2,3,4,5]
for i in l[0:len(l)]:
    print(i)


#while loop
l= [1,2,3,4,5]
i=0
while(i<len(l)):
    print(l[i])
    i = i + 1



#find even and odd numbers from list
j= [1,2,3,4,5,6,7,8,9]
for i in j:
    if i%2==0:
        print(i, " is even number")
    else:
        print(i," is odd number")




#I want indexing of this list
#Indexing always starts from 0
#positive index
l=["python", "scala", "spark"]  #0,1,2
f=len(l)
for i in range(0, f):
    print(i, "this is index of ", l[i])


#negative index
#logic
#here middle -3 representing length of list
#0 -3= -3
#1 -3= -2
#2 -3= -1
l=["python", "scala", "spark"]  #-1, -2, -3
g=len(l)
for i in range(0, g):
    print(i-g, "this is index of ", l[i])


#count using inbuild function
p=[10,20,10,20,30,10,40]
g=p.count(10)
print(g)


#count using logic
p=[10,20,10,20,30,10,40]
m=0
for i in p:
    if i==20:
        m=m+1
print(m)


#find index
#using index we can only find unique elements in list if we have duplicate elements in list so will have to use above logic
p=[10,20,10,20,30,10,40]
print(p.index(30))      #30 on 4th index


#find index which is not present in list
p=[10,20,10,20,30,10,40]
print(p.index(50))      #it will give error: 50 is not in list

'''

#append
#it will add elements at the end of the list
j=[10,20,10,20,30,10,40]
print("old list: ",j)
j.append(60)
print("new list: ",j)


#append in empty list
l=[]
for i in range(0,11):
    l.append(i)
print(l)


#append even number
k=[]
for i in range(0,11):
    if i%2==0:
        k.append(i)
print(k)


#insert function syntax
#index always start from 0
#insert(index, new element)
#new element will get insert at the given index
d=[2,4,5,1,3]
d.insert(0,100)
d.insert(4,200)
print(d)


#using extend function we can combine these two list
l1= [1,2,3,4,5]
l2= [1,4,9,16,25]
l1.extend(l2)    #combining the list
print(l1)



#remove()
l1= [1,2,3,4,5]
l1.remove(4)    #4 value removed not 3rd element
print(l1)



#pop()
#remove last element
s=[100,200,300,400]
print(s)    #printing s
s.pop()     #remove 400
print(s)
s.pop()     #remove 300
print(s)



#pop()
#remove as per indexing element
s=[100,200,300,400]
s1=s.pop(2)
print(s1, "removed using indexing by pop(2)")
print(s)

#reverse list unsing inbuild function
#reverse()
s=[100,200,300,400]
s.reverse()
print(s)


#reverse list using logic
l=[100,200,300,400]
empty_list=[]
for i in l[::-1]:
    empty_list.append(i)
print(empty_list)



#sort works for Ascending order
#reverse works for Descending order
#in sort also we can achieve Descending using sort(reverse=True)
l=[400,100,500,300,200]
l.sort()    #sort in Ascending order
print(l)


#Descending order using sort
#in sort also we can achieve Descending using sort(reverse=True)
l=[400,100,500,300,200]
l.sort(reverse=True)
print(l)


#find square of this list
l=[1,2,3,4,5]
#this output we want [1,4,9,16,25]
l1=[]
for i in l:
    k=i*i
    l1.append(k)
print(l1)


#we can also add two lists just like extend function
l1= [10,20,30]
l2= [40,50,60]
l3= l1+l2   #list concatenation
print(l3)