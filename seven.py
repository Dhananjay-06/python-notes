# #if,else,elsif
a= int(input("enter a number : "))
if (a>10):
    print("a is invalid")
elif (a==10):
    print("a is equal to 10 ")
else:
    print ("a is valid")


#match-case
name=input("enter your name : ")
match name :
    case "rahul":
        print("welcome",name)
    case "dhananjay":
        print("welcome",name)
    case _:
        print("you are not allowed")


#for loop 
name = "dhananjay"
for i in name:
    print(i)

for x in range (10):
    print(x,end=",")



#while loop 
sum=1
while(sum<=5):
  print(sum)
  sum=sum+1

#break and continue
for num in range(1, 6):
    if (num == 3):
        break  # Stops the loop when num is 3
    print( num)

for num in range(1, 6):
    if (num == 3):
        continue  # Skips printing 3
    print( num)


#functions
def sum(a,b):
    print (a,"+",b,"=",a+b)
a=int(input("enter a number : "))
b=int(input("enter a number : "))
sum(a,b)