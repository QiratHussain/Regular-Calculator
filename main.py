def add(n1,n2):
    return n1+n2
def substract(n1,n2):
    return n1-n2
def multiply(n1,n2):
    return n1*n2
def divide(n1,n2):
    return n1/n2
operations= {'+': add,'-': substract,'*':multiply,'/':divide,}
#=====================================
def calculate():
    num1= float(input("What is the first number: "))
    should_accumulate= True
    while should_accumulate:
        for symbol in operations:
            print(symbol)
        ops= input("Which operation do you want to perform? ")
        num2= float(input("What is the second number: "))
        answer= operations[ops](num1,num2)
        print(f"{num1} {ops} {num2} = {answer} ")
        choice= input(f"Type 'y' to continue with {answer} or 'n' to start a new calculation: ").lower()
        if choice=='y':
            num1= answer
        else:
            should_accumulate= False
            print('\n'*20)
            calculate()
# =========================================
calculate()
    
        
