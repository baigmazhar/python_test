#solved by logic
#interviewer more interested in this
g="abbbccdd"
count=0
for i in g:
    if i=="b":      #this condition will TRUE 3 times
        count= count+1
print("b count is: ",count)


#we also have inbuild function to count this
f="abbbccdd"
print(f.count("b"))     #this count function will directly count b



#replace
#replace syntax(old string, new string)
s="python is language"
s1= s.replace("python", "scala")
print("old string is ",s)
print("new string is ",s1)