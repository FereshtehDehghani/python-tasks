# Object Oriented Programming(OOP):


# customer service
# accounting
# manager

products = {
    'HeadPhone': {'price': 850000, 'stock': 4},
    'Mouse': {'price': 420000, 'stock': 10},
    'Keyboard': {'price': 1200000, 'stock': 0},
    'Monitor': {'price': 3500000, 'stock': 2},
}

Numbers=[1,2,6,8,9,3,4,7]
# HW) print all odd numbers in power three from numbers
print(list(filter(lambda x: x%2 !=0,list(map(lambda x:x**3,Numbers)))))

# HW) report all products with more than 1 item quantity in stock   
print({p:d for p,d in products.items() if d['stock']>1})        
# HW) sort products by price from expensive to cheap 
print(sorted(list(products.items()),key= lambda p:p[1]['price'],reverse=True))
# HW) check availability of product with a lambda
isAvailability =lambda x :products[x]['stock'] > 0
prod=input("Select Product or print \'X\' to exite? ")

print("Product availability in stock",isAvailability(prod))


input()



##############################################################################
# professional lambda:
op=lambda x: print("even") if x%2==0 else print("odd") 
op(8)


# lambda as parameter for python functions:
people=[('Ali',27) , ('Sara',18) ,('Nima',33)]
# sorted()
print(sorted(people ,key= lambda pr:pr[0]))
print(sorted(people ,key= lambda pr:pr[1]))



# map()
print( list( map( lambda x:x*1.2  , Numbers )) )
# filter()
print( list( filter( lambda x:x>4  , Numbers )) )

input()
#--------------------------------------------------------------
# Lamda functions
# inline anonymouse function تابع بی نام تک خطی

# lambda  output   :  operation 
func=lambda x: x**2

print(func(int(input('enter a number:'))))


func=lambda x: print(x**2+100)
func(int(input('enter a number:')))


add= lambda a,b: print(a+b)
add(220,120)






input()

# Comprehension: 
# [output for variable  in  collection   if  condition]
#  

print([x**2 for x in range(1,10)  if x%2==0])

print(["Even" if x%2==0 else "ODD" for x in range(1,10)])

names=['sara','ali','neda','nima']
print({name.upper() for name in names})


print({name: name.upper() for name in names})

names={'ali':'kamali' , 'nima':'rezaee' , 'sara':'imani' , 'neda':'peyravi'}
print({name: name.upper() for name,v in names.items()  if len(v)>5})

matrix=[[1,2,3],
        [4,5,6]]

# Nested For:
print([num for row in matrix for num in row])

















input()
#########################################################################


def FilteredProductsByPrice(productsList):
    return {productName: d for productName, d in productsList.items() if d['price'] > 500000 and d['stock'] > 0}

def DisplayProductsWithDiscount(productsList, discount):
    for productName, v in productsList.items():
        print(f"{productName} Price with {discount}% discount is: {v['price'] * (1 - discount / 100)}")

DisplayProductsWithDiscount(FilteredProductsByPrice(products), 20)

#####################################################################

def FilteredProductsByPrice(productsList):
    return  {productName: d  for productName,d in productsList.items() if d['price']>500000 and d['stock']>0}

# def DisplayProductsWithDiscount(productsList,discount):
#     [print(f'{productName} Price with {discount}% discount is: {v['price'] * discount/100}') for productName,v in productsList.items()]

DisplayProductsWithDiscount(FilteredProductsByPrice(products),20)



#############################################################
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