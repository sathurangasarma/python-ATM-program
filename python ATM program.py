
n = -1
x =5000
print("***** ATM menu *****")
print('1-check balance\n2-deposit money\n3-withdraw money\n4-exit')
while n<0:
    print("")
    print("balance: ",x)
    print("***** ATM menu *****")
    print('1-check balance\n2-deposit money\n3-withdraw money\n4-exit')
    y=int(input("enter your choice\neg-> 1 or 2 or 3, etc : "))
    data={1:'1-check balance',2:'2-deposit money',3:'3-withdraw money',4:'4-exit'}
    print(data.get(y),"below")
    if y==1:
        print("Your balance is Rs. ",x)
    elif y==2:
        z=int(input("enter amount to deposit: "))
        x=z+x
        print("Deposit successful\ncurrent balance is: Rs. ",x)
    elif y==3:
        a=int(input("enter the amount to withdraw: "))
        if a<=x:
          x=x-a
          print("withdrawal successful.\ncurrent balance is Rs. ",x)
        else:
          print("Insufficient balance.")
    elif y==4:
        print("Thank you for using the ATM.")
        break
    else:
        print("error")
