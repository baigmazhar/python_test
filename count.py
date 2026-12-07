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
#here we are replacing python with the scala word
s="python is language"
s1= s.replace("python", "scala")
print("old string is ",s)
print("new string is ",s1)


#join
#join both strings
s= "python is language"
j= "-".join(s.split())
print(j)

#print ASCI value for small alphabets
print("ASCI value for small alphabets")
print(ord("a"))
print(ord("b"))
print(ord("z"))


#print ASCI value for big alphabets
print("ASCI value for big alphabets")
print(ord("A"))
print(ord("B"))
print(ord("Z"))


#other characters
print("--------------------------------------------------------")
print("other characters")
print(ord('#'))
print(ord('$'))
print(ord('-'))
print(ord('%'))
print(ord('&'))
print(ord('|'))