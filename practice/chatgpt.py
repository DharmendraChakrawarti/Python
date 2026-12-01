# Q1. Create two variables: name and age. Store your name and age, then print both.

# name = "DC"
# age = 24
# print(name ,age)

# Q2. Create two numbers, a = 10 and b = 20. Print their sum.

# a =10
# b =20
# print(a+b)
  

# Q3. Take a user's name as input and print: Hello, [name]!

# name = str(input("enter ur name"))
# print ("hello,",name)

# Q4. Take two numbers as input and print their multiplication.

# a =int(input("enter number a-"))
# b =int(input("enter number b-"))
# print("multiplication is -", a*b)

# Q5. Write a program to check whether a number is even or odd.

# number =int(5)
# if number%2==0:
#     print("even")
# else:
#     print("odd")    

# Q6. Create a variable with value 100. Convert it into a string and print its data type.
# var = 100
# srt = str(var)
# print(type(srt))

# Q7. Write a program to find the largest of two numbers.
# a=2
# b=5
# if a>b:
#  print("a is garter")
# else:
#  print("b is garter")

# Q8. Print numbers from 1 to 10 using a for loop.
# for i in range(1,10):
#     print(i)

# Q9. Write a program to calculate the factorial of a number.
a=0
b=1
# for i in range(1,5):
#     print()

# Q10. Create a list of 5 fruits and print each fruit using a loop.
# a =["aam","kela","bihi","seb"]
# for i in a:
#     print(i)

# def sum(a,b):
#     return a+b

# a = 10
# b = 20
# print("sum is",sum(a,b))



# Q1. Create a function that takes a list of numbers and returns the largest number. Do not use max().

# def max_num(n):
#    max_n =0
#    for i in n:
#      if max_n <i:
#        max_n =i
#    return max_n
     
# n=[1,2,32,4,5] 
# print(max_num(n))

# Q2. Create a function that takes a string and returns the number of characters in it. Do not use len().

# def char_num(st):
#     lenth =0
#     for i in st:
#         lenth= lenth+1
#     return lenth
    
    
# print(char_num("dc"))
        
        # Q3. Create a dictionary containing your name, age and city. Print each key and value using a loop.

# dic = {"dc":"24","arpita1":"23","arpita2":"22"}
# for i in dic:
#     print(i , dic[i])

# Q4. Create a function that takes a list and returns a new list containing only even numbers.

# def even_n(lis):
#     ans =[]
#     for i in lis:
#         if i%2==0:
#             ans.append(i)
#     return ans
            
# lis =[1,2,3,4,5,6]
# print(even_n(lis))


# Q1. Find the smallest number in a list without using min(). Test with [-10, -5, -2, -20].

# def min_number(n):
#     m=float("inf")
#     for i in n:
#         if m>i:
#             m=i
#     return m

# n=[1,2,4,45,-5]    
# print(min_number(n))

# Q2. Count the frequency of every character in the string 'programming' using a dictionary.

# st = "dharmendra"
# dic = {}

# for i in st:
#     if i in dic:
#         dic[i] += 1
#     else:
#         dic[i] = 1

# print(dic)

# Q3. Create a function that takes a dictionary of student names and marks and returns the name 
# of the student with the highest marks. Do not use max().

# def fun(dic):
#     dum={}
#     mx = float("-inf")
#     for i in dic:
#         if mx<dic[i]:
#             mx=dic[i]
#             dum.update({i:dic[i]})
#     return dum
            
# dic ={"dc":100,"arp1":50,"arp2":99}
# print(fun(dic))

# Find the second-largest number in a list without using sort() or max().

# li =[1,2,3,4,5,6,7,33]
# first=float("-inf")
# sec =float("-inf")

# for i in li:
#     if i> first:
#         first=i
        
# for i in li:
#     if i> sec and i!=first:
#         sec=i

# print(sec)