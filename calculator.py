#python calculator

#function for add
def add(num1,num2):
   return num1+num2

#function for subtraction
def sub(num1,num2):
   return num1-num2

#function for multiplication
def multi(num1,num2):
   return num1*num2

#function for division
def divi(num1,num2):
   return num1/num2

#function for remainder
def remen(num1,num2):
   return num1//num2

#function for average
def avg(num1,num2):
   return (num1+num2)/2

num1=int(input("enter your first number: "))
num2=int(input("enter your second number: "))


print("select the option\n"\
      "1.addition\n"\
        "2.subtraction\n"\
            "3.multiplication\n"\
                "4.division\n"\
                    "5.remainder\n"\
                        "6.average\n")

select=int(input("enter your selection: "))

if select==1:
   print (add(num1,num2))

elif select==2:
   print(sub(num1,num2))

elif select==3:
   print(multi(num1,num2))

elif select==4:
   print(divi(num1,num2))

elif select==5:
   print(remen(num1,num2))

elif select==6:
   print(avg(num1,num2))

else:
   print("wrong choice\n"\
         "please enter correct choice\n")
