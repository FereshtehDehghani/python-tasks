# sum() # makes summation of all numbers in any collection
# len() # counts all items in any collection
# max() # find maximum value of a collection
# min() # find minimum value of a collection

print(tuple(x for x in range(5)))

#############################################################

# 4 Types of functions(in all programming languages):

# 1) no parameter/ no return value
def ADD1():
    n1=int(input('Enter a value:'))
    n2=int(input('Enter another value:'))
    res= n1+n2
    print(f'Result add1  is : {res}')

ADD1()

# 2) with parameter / no return value

def ADD2(n1 ,n2):
    res= n1+n2
    print(f'Result add1  is : {res}')

ADD2(int(input('Enter a value:')) ,int(input('Enter a value:')))




# 3) no parameter / with return

def ADD3():
    n1=int(input('Enter a value:'))
    n2=int(input('Enter another value:'))
    res= n1+n2
    return res

print(ADD3())

# 4) with parameter / with return value

def ADD4(n1 ,n2):
    return n1+n2


result=ADD4(int(input('Enter a value:')) ,int(input('Enter a value:')))

print(result)










###############################################################
def ReportTopStudents():
    students=['sara' ,'neda','saman','ali','tara']
    averageLst=[78,90,56,90,88]
    topStudents=[]
    max_number=max(averageLst)
    for i in range(len(averageLst)):
        if averageLst[i]== max_number:
            
            topStudents.append(students[i])
            
    print(topStudents)        


ReportTopStudents()


def GetTotalGrates():
    grades=[]
 
    while True:
        grades.append(int(input("enter number: ")))
        if input('press s to stop')=='s' : break

    print(sum(grades) ,' is total grades amount.')

#----------------------------------------------------

GetTotalGrates()






input()

#######################################################
def ADD():
    number1=int(input('Enter first number:'))
    number2=int(input('Enter second number:'))
    print( number1+number2 )

ADD()

input()
###############################################################
# Code management:
# + easy devlopement
# + easy problem solving(debug)
# + write once, use many time(No repeat in coding)
# + easy team work

# Functional coding:
# function is a worker which accepts task and waits to be called


# making function:
def Greeting():
    print('Dear user welcome to this app')
    
# calling function:

Greeting()