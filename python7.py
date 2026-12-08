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


#vise-versa we can find aphabets using character
print(chr(97))
print(chr(66))
print(chr(36))


#upper case and lower case using inbuild function
print("-----------------------------------------")
print("'upper case'")
a= "python"
print(a.upper())


print("'lower case'")
b= "JAVA"
print(b.lower())


#Now do thing upper case and lower case using logic
#here logic is a=97, A=65, 97-65=32
#lower to upper
str= "a"
b=ord(str)-32
print(chr(b))

#printing lower to upper
strb= "b"
bb= ord(strb)-32
print(chr(bb))

#printing lower to upper
strz= 'z'
zz=ord(strz)-32
print(chr(zz))

#printing upper to lower
strZ= "Z"
ZZ=ord(strZ)+32
print(chr(ZZ))

#printing upper to lower
strC= "C"
ch=ord(strC)+32
print(chr(ch))

"""
language= "python"
l= ord(language)-32
print(chr(l))


#passing realtime input
str=input("Enter the string: ")
new=ord(str)-32
print(chr(new))


str=input("Enter the string: ")
print("you have entered: ",str)
if ord(str)>=97 and ord(str)<=122:
    k=ord(str)-32
    print("your response: ",chr(k))
elif ord(str)>=65 and ord(str)<=90:
    j= ord(str)+32
    print("your response: ",chr(j))
"""

s='python'
print(s.title())


j= "I am learning DE"
print(j.startswith("I"))
#output: TRUE

j= "I am learning DE"
print(j.endswith("de"))
#output: False


#isalnum ---> (a to z, A to Z, 1 to 9) ---character+digit ---eg. s="abc123"
#isalpha ---> (a to z, A to Z) ---character only ---eg. s="abcABC"
#isdigit ---> (0 to 9)  ---digit only ---eg. s="123"

s=input("Enter the string: ")
if s.isalpha():
    print("you have entered: ",s, ",which is alphabet")
elif s.isdigit():
    print("you have entered: ",s, ",which is number")
elif s.isalnum():
    print("you have entered: ",s, ",which is number+alphabet")


