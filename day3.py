# # Program to accept three paper marks and find maximum using nested if-else

# p1 = int(input("Enter marks of paper 1: "))
# p2 = int(input("Enter marks of paper 2: "))
# p3 = int(input("Enter marks of paper 3: "))

# # checking which paper has highest marks
# if p1 > p2:
#     if p1 > p3:
#         print("p1 is max")
#     else:
#         print("p3 is max")
# else:
#     if p2 > p3:
#         print("p2 is max")
#     else:
#         print("p3 is max")
# ____________________________________________________________________________________________

# WAP to accept percentage and 
# if per > 90 ==>'A'
# per >80 ==>'B'
# per >60 ==>'C'
# PER<60 ==> FAIL
# per = int(input("Enter percentage : "))
# if per>80:
#     print("A")
# elif per>60:
#     print("C")
# else:
#     print("FAIL BC")
# ____________________________________________________________________________________________
# indexing and slicinig are not possible in distionaries 
# myinfo={
#     "name":"prem purohit",
#     "age": 22,
#     "city": "BUtibori",
#     "marks": 85.6
# }
# print(myinfo)
# print(type(myinfo))
# _____________________________________________________________________________
# mydict={
#     101:"prem",
#     102:"ayush",
#     "103":"rashmika",
#     "104":"shanty",
#     101:"ayush",
#     104:"ayush"
# }
# print(mydict)
# _____________________________________________________________________________
#  with the help of the key we have to print values
# a = mydict[102]
# print(a)
# _____________________________________________________________________________
#  updating value of the key
# a=mydict[102] = "jon"
# print(a)
# _____________________________________________________________________________
# printing only key
# for x in mydict:
#     print(x)
# _____________________________________________________________________________
# only printing values
# for x in mydict.values():
#     print(x)
# _____________________________________________________________________________
# printing both key and value
# for x,y in mydict.items():
#     print(x,y)
# _____________________________________________________________________________
# if i had to add new key and value pair in my dictionary 
# mydict["mobile no."]=9307950643
# print(mydict)
# _____________________________________________________________________________
# IMPPP::if we have to rep binary data lie images and videos etc.
# mydict ={
#     101:"Prem"
#     "professional":"developer",
#     "empid":1001
# }
# mydict.pop(101)
# print(mydict)
# # pop() methiod renoves pair by specific key name 
# _____________________________________________________________________________
# STRING SLICING
# R-->L ==>{ +ve indexing } ==> 0,1,2,3,4,5
# L-->R ==>{ -ve indexing } ==> -6,-5,-4,-3,-2,-1
# name =     "prempurohit"
# # indexing =012345678910
# print(name[0])
# print(name[1])  
# print(name[-1])
# print(name[0:5])
# print(name[1:])
# print(name[:5])
# print(name[:])
# print(name[1:10:2])
# print(name[::-1])
# _____________________________________________________________________________
# s= "help4code is a best platform for practicing programming"
# print(s.find("help4code"))
# print(s.find("python"))
# print(s.find("programming"))
# # IMP :: it gives default value -1 for the value not present in it 
# _____________________________________________________________________________
#  using joion function
# s="prem","shanty","Dhruv"
# m='|'.join(s)
# print(m)
# _____________________________________________________________________________
# s="Python is the high level progg language"
# print(s.lower())
# print(s.upper())
# print(s.swapcase())
# print(s.title())
# print(s.capitalize())
# _____________________________________________________________________________
# print("subject marks: ")
# phy = 50
# chem =60
# math =70
# print("physics={} chemistry={} math={}".format(phy, chem, math))
# print("physics={0} chemistry={1} math={2}".format(phy, chem, math))
# print("physics={x} chemistry={y} math={z}".format(x=phy, y=chem, z=math))
# total = phy + chem + math
# print("Total marks",f"{total}")
# print("Roll no=", "7".zfill(4))
# _____________________________________________________________________________
# print('prashantjha777'.isalnum())   # True
# print('prashantjha'.isalpha())      # True
# print('777f'.isdigit())
# print('sdsdsdsd'.islower())
# print(''.islower())
# print('PRASHANT'.isupper())
# print('My Name Is Prashant'.istitle())
# print(''.istitle())
# print(' '.isspace())
# print("Hello".startswith("He"))
# print("Hello".endswith("lo"))
# _____________________________________________________________________________
# BODMAS
# a=50
# b=30
# c=20
# d=10
# print((a+b)*c/d)
# print((a-b)*(c/d))
# print(a+(b*c)/d)
# _____________________________________________________________________________
# x=['A', 'B', 'C']
# y=['A', 'B', 'C']
# z=[1, 2, 3, 4]
# print(x==y)  # True
# print(x==z)  # False
# print(x != z) # True
# cd
# name ="Prem"
# data=['a','e','i','o','u']
# vowels =0
# con    =0
# for i in name:
#     if i in data:
#         vowels += 1
#     else:
#         con += 1
# print("vowels=",vowels)
# print("consonants=",con)

