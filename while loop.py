n=8
while (n!=0):
    if(n%2==0):
        print("The number is even")
    else:
        print("The number is odd")

    n=0


#while loop with range function
#sum of 1 to 11
#here we are directly providing end in range function
sum = 0
for i in range(1, 11):
    sum = sum + i
print(sum)


#here we are doing n+1 in range function
n = 5
sum = 0
for i in range(1, n+1):
    sum = sum + i
print(sum)

