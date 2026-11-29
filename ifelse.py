'''
n=int(input("Enter an integer: "))
if(n % 2 ==0):
    print(n,"is a even number")
else:
    print(n,"is a odd number")
'''

a=100
b=34
c=89

# maximum number
if(a>b) and (a>c):
    print(a,"is greater number")
elif(b>a) and (b>c):
    print(b,"is greater number")
else:
    print(c,"is greater number")

# minimum number
if(a<b) and (a<c):
    print(a,"is lower number")
elif(b<a) and (b<c):
    print(b,"is lower number")
else:
    print(c,"is lower number")


'''
for loop tracing
for i in range(1,10):
    print(i)
    
    #loop area
    
#out of loop area

how actually tracing is happening
start for i in range(1,10):--->     print(i)-1     #first iteration
                                    print(i)-2      #second iteration
                                    print(i)-3      #third iteration
                                    print(i)-4      #fourth iteration
                                    print(i)-5      #fifth iteration
                                    print(i)-6      #sixth iteration
                                    print(i)-7      #seventh iteration
                                    print(i)-8      #eight iteration
                                    print(i)-9      #ninth iteration
loop exit because it goes till n-1
'''


for i in range(1,10):
    if i%2==0:
        print(i,"is even")
    else:
        print(i,"is odd")


total = 0
for i in range(1,5):
    total = total + i
    print(total)


#prime number
for i in range(1,8):
    if i%2==1:
        print(i,"prime number")
    else:
        print(i,"not prime number")

'''
#infinite loop
x=1
while x!=0:
    print(x)
    x=x+
'''

# for loop
n=10
sum=0
for i in range(1,n+1):    sum=sum+i
print(sum)

# while loop
n=10
i=1
sum=0
while i<n+1:
    sum=sum+i
    i=i+1
print(sum)


n=7
i=1
while i<=n:
    i = i+1
print(i)



2
4
6
8
10

1
3
5
7
9
'''
#even odd numbers
m=int(input("Enter an integer: "))
while m != 0:

    if m%2==0:
        print(m," This is even number")
    else:
        print(m," This is odd number")


    m=0



#even odd numbers
k=int(input("Please enter the integer value: "))
while k != 0:
    if k%2==0:
        print(k," This is even number")
    else:
        print(k," This is odd number")

    k=0

'''















for t in range(1,10):
    if t%2==0:
        print(t," This is prime number")
    else:
        print(t," This is not prime number")



for i in range(1,10):
    if i==7:
        print("stop here")
        break
    print(i)
print("I came out of for loop")


for i in range(1,10):
    if i==7:
        print("stop here")
        continue
    print(i)
print("I came out of for loop")










#even odd number
#while loop
k=6
while k!=0:
    if k%2==0:
        print(k," This is even number")
    else:
        print(k," This is odd number")
    k=0


#break and continue
print("-------------------------")
#continue
for j in range(1,10):
    if j==7:
        print("skip this iteration")
        continue
    print(j)



numbers = [10,15,20,25,30]

for num in numbers:
  if num%2==0:
    print("even number")
  else:
    print("odd number")