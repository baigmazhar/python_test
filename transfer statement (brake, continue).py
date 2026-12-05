#brake
for i in range(1, 11):
    if i==7:
        print("now i=7 and will stop here")
        break
    print(i)
print("we come out from loop")


#continue
for i in range(1, 11):
    if i==7:
        print("now i=7 and will skip this number and continue with the further number")
        continue
    print(i)
print("we come out from loop")


#pass---we use this when we want empty block means we don't want to print something
for i in range(1, 5):
    if i%2==0:
        print("Even number")
    else:
        pass


#pass---we use this when we want empty block means we don't want to print something
for i in range(1, 5):
    if i%2==0:
        pass
    else:
        print("Odd number")