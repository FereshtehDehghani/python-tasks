

def Calculator():
    num1=int(input('Enter number1: '))
    num2=int(input('Enter number2: '))
    return num1+num2 , num1-num2  , num1*num2 , num1/num2 
  
def pickOperand(selectedOperand):  
    plus,sub,crs,div = Calculator()
    if selectedOperand == "+":
         print(plus)
    elif selectedOperand == "-":
       print(sub)
    elif selectedOperand == "*":
       print(crs)
    elif selectedOperand == "/":        
         print(div)
                              

def PrintOperand():
    operands =["+","-","*","/"]

    for x in operands:
       print(x)
       
              
def GetOperand():    
   while True:
       op= input("Select Operand or print \'X\' to exite? ")
       if(op == "x"): 
           break
       else:
          pickOperand(op)
        
             
PrintOperand() 
GetOperand()  



     
     
         
         


  
      
    
    