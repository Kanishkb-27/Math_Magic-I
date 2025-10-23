#Program to find if a number is armstrong number
number=int(input("Input your number"))
#Calculate number of digits
digits=len(str(number))
#Initialize the result variable with 0
result=0
temp=number
while temp>0:
    digit=temp%10
    result+=digit**digits
    temp//=10
if number==result:
    print(number,"is an Armstrong number")
else:
    print(number,"is not an Armstrong number")