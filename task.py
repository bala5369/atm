# ATM application simulation

acc=50000
password="5369"
card="b"

s= input("insert the card")

if card=="b":
    print("welcome bala")

    v= input("enter the password:")
    if v==password:
        print("choose the option:")
        print("1. balance enq")
        print("2. withdraw")


        p= input("enter your choice(1/2):")

        if p =="1":
            print("account balance is:", acc)
        elif p =="2":
            a=int(input( "enter the amount:"))
            if a<=acc:
                acc-=a
                print("transaction successful")
                print("remaining bal is:",acc)
                   
            else:
                print("insufficient bal!")
        
        else:
             print("invaild option")
    else:
        print("invalid password")
else:
    print("invalid card")
         
            
            
        

    
    



