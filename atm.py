def atm():
    a="1234567890qwertyuiop"
    money=100
    while True:
        print("1. check bal")
        print("2. withd bal")
        print("3. depos bal")
        print("4. exit. bal")
        b=input("enter your password")
        if a==b:
            print("unlock sucessfully")
        else:
            print("try again, invalid password")
            break
        a=int(input("enter choice "))
        if (a==1):
            print("your balc is",money)

        elif(a==2):
            withdraw=int(input("enter amount for withdraw "))
            if (withdraw>=money):
                print("withdraw amount",withdraw)
                
            else:
                print("insuficent bal")
            money=money-withdraw

        elif(a==3):
            deposit=int(input("enter deposit amount "))
            money=money+deposit

        elif(a==4):
            print("thanks for visting")
            break

        else:
            print("Error 404")

atm()






