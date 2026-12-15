'''
#Set
# s={1,2,3,4}
# print(type(s))
#
# s={}  # empty set
# print(type(s))

s=set()
print(type(s))

Duplicates are not allowed
indexing not support
slicing also not allowed
heterogeneous elements can allowed
we can define set element by comma seperated within {} -curly bracket
ex) s={1,2,3,4,5}
it is one mathematical concept
it support union , unionall , intersect etc ...
if we want to define  empt set  we have to use set() - inbuilt keyword
in set order is not define
s={1,1,2,3,3,4,5}


#set
s={1,2,3,4}
print(type(s))

#dictionary
s={}  # empty set
print(type(s))

#set
s=set()
print(type(s))


#dictionary
d={1:2,2:4,3:9,4:16,5:25}
print(d)
d[5]=32     #here 5 is key and 32 is value which we are modifying   #mutable
print(d)


#we will use some inbuild functions on dictionary
#delete function
d={1:2,2:4,3:9,4:16,5:25}
del d[5]    #delete 5th key #delete particular key
print(d)

#clear entire dictionary
d={1:2,2:4,3:9,4:16,5:25}
d.clear()   #element got deleted
print(d)


d={1:2,2:4,3:9,4:16,5:25}
del d   #dictionary got deleted     #it will throw error d is not defined
print(d)


#find length of dictionary
d={1:2,2:4,3:9,4:16,5:25}
k=len(d)
print(k)


#find value for specific key
d={1:2,2:4,3:9,4:16,6:25}
print(d[10])    #gives Key error means 10 key is not defined
'''

#here it will work bcoz we are passing valid key which is present in dictionary
d={1:2,2:4,3:9,4:16,6:25}
print(d[6])    #gives output for 6 key

#get keys
d={1:2,2:4,3:9,4:16,6:25}
print(d.keys())

#get values
d={1:2,2:4,3:9,4:16,6:25}
print(d.values())


d={1:2,2:4,3:9,4:16,6:25}
k=d.keys()  #stored in k variable
l=d.values()    #stored in l variable
print(k)
print(l)


#find keys using for loop
k={1:2,2:4,3:9,4:16,6:25}
for i in k.keys():
    print(i)



#find keys using for loop
v={1:2,2:4,3:9,4:16,6:25}
for i in v.values():
    print(i)


#find key and values using for loop
d={1:2,2:4,3:9,4:16,6:25}
for k,v in d.items():
    print("key: ",k,"values: ",v)


#convert both lists in dictionary in key value pair
L1=[1,2,3,4,5]  # key
L2=[1,4,9,16,25]  # value
#output we need----     d={1:1,2:4,3:9,4:16,5:25}
#
#core logic
if len(L1)!=len(L2):
    print("we can not create d")
else:
    for i in range(0,len(L1)):  # 0 , 5
        d[L1[i]]=L2[i]
print(d)

#count the character and store in dictionary form
s='abcaabd'
#d={a:3,b:2,c:1,d:1}
d={}
for i in s:
    if i in d:
        d[i]=d[i]+1
    else:
        d[i]=1
print(d)
#tracing   - for i in s :  i =a  if a in d : False ,else d[a]=1# - d={a:1}
             #i=b                  b in d    :False     d[b]=1     -d ={a:1,b:1}
             #i=c


s='python java python scala java python'
#{'python':3,'java':2,'scala':1}
k=s.split() # List
print(k)    #for debugging purpose
d={}
for i in k:
    if i in d:
        d[i]=d[i]+1
    else:
        d[i]=1
print(d)



#Find out duplicate characters in a string
s='programming'
#['r','g','m'] #Duplicates
d={}
for i in s:
    if i in d:
        d[i]=d[i]+1
    else:
        d[i]=1
print(d)
l=[]
for i in d:
    if d[i]>1:      #meaning d[r]>1
        l.append(i)
print(l)
