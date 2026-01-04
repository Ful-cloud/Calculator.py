
#this project to make a calculator it was made bt 16 years Abdullah alamir
num1 = float(input("please enter the first number here:")) #create var that carries input and makes sure it's a number
operator = input("please enter the opertaor:") #take the required operartion
num2 = float(input("please enter the second number here:")) #create var that carries input 
  
  
if operator == "+": #if condition to do the required operation the client asks for
  print(num1 + num2)
elif operator == "-":
  print(num1 - num2)
elif operator == "/":
  print(num1 / num2)
elif operator == "*":
  print(num1 * num2)
elif operator == "^":
  print(num1 ** num2)
elif operator == "root":
  num2 = None
  print(num1 ** (1 / 2))
elif operator == "cubic root":
  num2 = None
  print(num1 ** (1 / 3))


else:
    print("wrong operator please try again later") #if there is error that voids unreasonable answers
  
