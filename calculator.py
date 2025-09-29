#CALCULATOR

def add(n1,n2):
    return n1+n2
def sub(n1,n2):
    return n1-n2
def mul(n1,n2):
    return n1*n2
def div(n1,n2):
    return n1/n2
operations={ 
    "+":add,
    "-":sub,
    "*":mul,
    "/":div,
}
n1=float(input("Type the first number: "))
for symbol in operations:
    print(symbol)
operation_symbol=input("Pick a symbol:")
n2=float(input("Type the second number: "))
answer=operations[operation_symbol](n1,n2)
print(f"{n1} {operation_symbol} {n2} ={answer}")
