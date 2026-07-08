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
logo= '''
 _____________________
|  _________________  |
| | JO           0. | |
| |_________________| |
|  ___ ___ ___   ___  |
| | 7 | 8 | 9 | | + | |
| |___|___|___| |___| |
| | 4 | 5 | 6 | | - | |
| |___|___|___| |___| |
| | 1 | 2 | 3 | | x | |
| |___|___|___| |___| |
| | . | 0 | = | | / | |
| |___|___|___| |___| |
|_____________________|

(Regular Calculator)
'''
#=====================================
def calculate():
    print(logo)
    num1= float(input("What is the first number: "))
    should_accumulate= True
    while should_accumulate:
        for symbol in operations:
            print(symbol)
        ops= input("Which operation do you want to perform? ")
        if ops not in operations:
            print("\n operation not available. ")
            print("\n"*10)
            should_accumulate= False
            calculate()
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
    
        
