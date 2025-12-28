
def start():
    print("\n")
    print("\n")
    print("\t \t \t \t \t MyLaptop Shop")
    print("\n")
    print("\t \t \t \t \t Balaju,KTM | 245")
    print("\n")
    print("....................................................................................")
    print("\t \t \t \t  Hello! you're welcome to our shop")
    print(".....................................................................................")
    print("\n")
 
start()

from read import display
from operation import idd,Quantity,bill,Quantity1,bill1,total_User_purchased,total_price_including_vat
from write import invoice, update, update2




def looping():
    loop=True
    while loop==True:
        print("....................................................................................................................................")
        print("..................................................................................................................................")
        print("You are requested to select useful option")
        print("..................................................................................................................................")
        print(".................................................................................................................................")
        print("\n")
        print("Please! press 1 if youre intetested to sell to customers")
        print("Please! press 2 if you're interested to buy from manufacturers:")
        print("Please! press 3 if you want ro exit.")
        print("\n")
        print("...........................................................................................................................")
        print("\n")

        
        input_system=int(input("Enter the options to continue: "))
        print("\n")

        if input_system==1:
            print("...........................................................................................................................................")
            print("Details for bill")
            print("........................................................................................................................................")
            name=input(" Enter your Name: ")
            number=input("Enter your phone number: ")
            print("\n")
            print("............................................................................................................................................")
            print("\n")
            if  name.isalpha() and number.isdigit():#checks name should be in string and the number in integer
                display()
                User_ID=True
                while User_ID == True:
                    try:
                        User_ID=int(input("Please! enter the id for the laptop you want to purchase: "))
                    except ValueError:
                        print(" Exception caught! Invalid input type")
                
                idd(User_ID)
                Quantity(User_ID)
                invoice()
            
    
                c=input("Do you want to buy more (y/n): ")# asking if User wants to buy more ,if yes the loop will continue asking all again from id validation
                while c=="y":
                    User_ID =int(input("Enter the ID for the laptop you want to buy: "))
                    idd(User_ID)
                    Quantity(User_ID)
                    c=input("Do you want to buy more (y/n): ")
                
                
                
                bill(total_User_purchased,name,number)
                update(total_User_purchased,name,number)
            else:
                print("Sorry! invalid input type")#prints this  if the datatype for name and number will be entered wrong
            
        elif input_system==2:#if user wants to purchase from manufacturers
            name=input(" Enter your Name: ")
            number=input("Enter your phone number: ")
            print("---------------------------------------------------------------------------------------------------------------------------------")
            print("Here are the available options for the laptop")
            if name.isalpha() and number.isdigit():#checks name should be in string and the number in integer
                display()
                User_ID=True
                while User_ID==True:
                    try:
                        User_ID=int(input("Please! enter the id for the laptop you want to buy: "))
                    except ValueError:
                        print(" Exception caught!Invalid input type")

                idd(User_ID)
                Quantity1(User_ID)
                invoice()
                c=input("Do you want to buy more (y/n): ")

                while c=="y":
                    User_ID=int(input("Please! enter the id for the laptop you want to purchase: "))
                    idd(User_ID)
                    Quantity1(User_ID)
                    c=input("Do you want to buy more (y/n): ") 
                
                print("\n")
                bill1(total_User_purchased,total_price_including_vat,name,number)
                update2(total_User_purchased,total_price_including_vat,name,number)
            else:
                print("Sorry! invalid input type")
        elif input_system==3:# exits from system
            print("Thank you! for using our website")
            print("\n")
        else:
            print("Your option",input_system,
                  "doesnot seem to match our critreia.Please look at the options and try again later")#prints this if non of the option matches

looping()

