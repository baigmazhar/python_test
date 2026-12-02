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