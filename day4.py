# for i in range(1,5):
#     if i==3:
#         break
#     print(i)
# _____________________________________________________________________________
# for i in range(1,5):
#     if i==3:
#         continue
#     print(i)
# _____________________________________________________________________________
# for i in range(5,0,-1):
#     if i==3:
#         continue
#     print(i)
# _____________________________________________________________________________
# for i,j in zip(range(1,6),range(5,0,-1)):
#     if i==3 and j==3:
#         continue
#     print(i," ",j)
# _____________________________________________________________________________
# username=""
# password=""

# while username !="admin" and password !="hello":
#     username=input("Enter user name: ")
#     password=input("Enter password: ")
# _____________________________________________________________________________
# n=int(input("Enter a number: "))
# sum=0
# i=1
# while i<=n:
#     sum=sum+i
#     i=i+1
# print("Sum of first ",n," natural numbers is: ",sum)
# _____________________________________________________________________________
# name="prashant"
# # removing duplicates from the string
# newname=""
# for i in name:
#     if i not in newname:
#         newname=newname+i   
# print(newname)
#  _____________________________________________________________________________
# WAP to reverse a string using a loop
# name="prashant"
# revname=""
# for i in name:
#     revname=i+revname
# print(revname)
# _____________________________________________________________________________
# mycart=[10,20,200,300,800,60,700]
# for i in mycart:
#     if i>400:
#         print("This is my purchased cart item : ")
#         continue
#     print(i)
# _____________________________________________________________________________
# Palindrome String 
# name ="racecar"
# if name == name[::-1]:
#     print("This is a palindrome string")
# else:
#     print("This is not a palindrome string")       
# _____________________________________________________________________________
# Anagram
# WAp to chack if two strings are Anagram of each other 
# LOGIC : check if the character counts in both the string are same 
# SAMPLE INPUT : "listen" and "silent "
# SAMPLE OUTPUT : "This is an Anagram"
# str1=input("Enter first string: ")
# str2=input("Enter second string: ")
# if sorted(str1)==sorted(str2):
#     print("This is an Anagram")
# else:
#     print("This is not an Anagram")
# _____________________________________________________________________________
# Add key value pair to dictionary 
# QUESTION : WA function to add key value pair to dictionary
# Logic : USe square brackets or the updated() method 
# SAMPLE INPUT : 
# _____________________________________________________________________________
n= int(input("Enter the no. of rows: "))
for i in range(1,n+1):
    for j in range(1,n+1):
        print(n+1-i,end=" ")
    print()