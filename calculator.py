
def Sum():
    num1=int(input("Enter first number: "))
    num2=int(input("Enter second number: "))
    
    print("Sum is:",num1+num2)
    
       
def Subtraction(num1,num2):
    
    print("Subtraction Is: ",num1-num2)
    
         
 
def Multiplication():
      num1=int(input("Enter first number: "))
      num2=int(input("Enter second number: "))
      return num1*num2
    
    
def Division(num1,num2):
      return num1/num2
  
  
 
def pickOperand(selectedOperand):  
    if selectedOperand == "+":
         Sum()
    elif selectedOperand == "-":
        num1=int(input("Enter first number: "))
        num2=int(input("Enter second number: "))
        Subtraction(num1,num2)
    elif selectedOperand == "*":
         print(Multiplication() )
    elif selectedOperand == "/":
         num1=int(input("Enter first number: "))
         num2=int(input("Enter second number: "))
         print(Division(num1,num2))
                        
             
    
            
          
      
operands =["+","-","*","/"]

for x in operands:
    print(x)

while True:
    
     op= input("Select Operand or print \'X\' to exite? ")
     if(op == "x"): 
          break
     else:
         pickOperand(op)
     
     
         
         


  
      
    
    