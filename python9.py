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

'''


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