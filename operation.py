name=""
number=0
unit_price=0

Product_name=" "
Quantity_selected_by_user=0
Price_selected=0
total_price=0
User_purchased=[]
selected_laptop=0
c="y"
laptop_file=""
total_User_purchased=[]
User_ID=0
User_Quantity=0   
shipping_cost="y"
shipping_cost=" n"
total_price_including_vat=0
vat_rate=0.13

import datetime
from read import Dictionary
def Date():
    year = str(datetime.datetime.now().year)
    month = str(datetime.datetime.now().month)
    day = str(datetime.datetime.now().day)
    Date = year+"-"+month+"-"+day
    return Date

#Function for defining Time 
def Time():
    hour = str(datetime.datetime.now().hour)
    minute = str(datetime.datetime.now().minute)
    Time = hour+":"+minute
    return Time


# id validation
def idd(User_ID):
    while User_ID <=0 or User_ID > len(Dictionary):
        print("Sorry! the id is invalid")
        print("\n")
        User_ID =int(input("Enter the ID for the laptop you want to buy: "))
    
  #Quantity validation  
def Quantity(User_ID):
    User_Quantity=int(input("Enter how many quantity of laptop you want to buy:"))
    
    selected_laptop=int(Dictionary[User_ID][3])# this represents the 3rd index of Dictionary where quantity is assigned
    while User_Quantity <=0 or User_Quantity > selected_laptop:
        print("This quantity is not available")
        print("\n")
        User_Quantity=int(input("Enter how many quantity of laptop you want to buy:"))
        c=input("Do you want to continue? (y/n):")#Asking if user wants to continue,if it is yes ,the loop runs starting from id validation
        if c=="y":
            continue
        else:
            break
    
    User_purchased= []#Defining a empty dictionary
    Product_name = Dictionary[User_ID][0]
    Quantity_selected_by_user=(User_Quantity)
    unit_price=Dictionary[User_ID][2]
    Price_selected=Dictionary[User_ID][2].replace("$",'')
    total_price=int(Price_selected) * int(Quantity_selected_by_user)
    print( "The product you choose is =",Product_name)
    print("The quantity you choose is =",Quantity_selected_by_user)
    print("The total_price is $=",total_price)

   # appending the product_name,Quantity_selected_by_user,unit_price,total_price in User_purchased dictionary
    User_purchased.append(Product_name)
    User_purchased.append(Quantity_selected_by_user)
    User_purchased.append(unit_price)
    User_purchased.append(total_price)

    #appending the whole dictionary User_purchased into a new dictionary total_User_purchased
    total_User_purchased.append(User_purchased)
   
    
    print("Your purchased items are",total_User_purchased)
    Dictionary[User_ID][3]=int(Dictionary[User_ID][3])-int(User_Quantity)
    print("The remaining quanity in the shop is",Dictionary[User_ID][3])
    
    return total_price# returning the total_price
   


def shipping(Price):
        shipping_cost=input("DO you want your laptop to be shipped?(y/n): ")#Asking if user want shipping or not
        if shipping_cost=="y":
            a=input("Do you wany to ship this outside the counrty?: ")
            if a=="y":
                Grand_total_cost=str(Price+50)#adding the shipping cost
            else:
                Grand_total_cost=str(Price+20)#adding the shipping cost
                print("\n")
        elif shipping_cost=="n":
            Grand_total_cost=str(Price)
                    
        else:
            print("Not shipped")
            print("\n")
            
        return Grand_total_cost

def bill(total_User_purchased,name,number):
    Price=0
    row_number=1
    if total_User_purchased==[]:
        print("Sorry! It seems like no purchase has been made")
    else:
        print("----------------------------------------------------------------------------------------------------------------------------------")  
        print("\t\t\t\t\t\t\t Genereted Bill"+"\n")
        print("----------------------------------------------------------------------------------------------------------------------------------------")
        print("Date: "+Date()+"\n")#shows the current date
        print("Time: "+Time()+"\n")#shows the current time
        print("Name of costumer:"+str(name)+"\n")
        print("Customer phone number:"+str(number)+"\n")
        print("-------------------------------------------------------------------------------------------------------------------------------------------")
        print("\n")
        print("Laptop_id\tLaptop name\tQuantity\tUnit_Price\tTotal_Price")
        print("----------------------------------------------------------------------------------------------------------------------------------")
        print("\n")
        for item in total_User_purchased:#iterates through the dictionary
            print(str(row_number)+"\t\t"+str(item[0])+"\t"+str(item[1])+"\t\t"+str(item[2])+"\t\t$"+str(item[3]))
            row_number +=1 
            Price +=int(item[3])
            print("\n")
        print("................................................................................")
        print("\t\t\t\t\t\t\t\tTotal_price=$"+str(Price))#prints the total_price
        Grand_total_cost=shipping(Price)# Call shipping(Price) function
        print("\t\t\t\t\t\t\t\tGrand_Total_cost=$"+ str(Grand_total_cost))#prints the total_price including either including shipping cost or total_price as Grand_total_cost
        



def Quantity1(User_ID):
    User_Quantity=int(input("Enter how many quantity of laptop you want to order:"))
    
    selected_laptop=int(Dictionary[User_ID][3])
    while User_Quantity <=0 or User_Quantity > selected_laptop:
        print("This quantity is not available right now")
        print("\n")
        User_Quantity=int(input("Enter how many quantity of laptop you want to order:"))
        c=input("Do you want to continue? (y/n):")
        if c=="y":
            continue
        else:
            break

    User_purchased= []#Defining a empty dictionary
    Product_name = Dictionary[User_ID][0]
    Quantity_selected_by_user=(User_Quantity)
    unit_price=Dictionary[User_ID][2]
    Price_selected=Dictionary[User_ID][2].replace("$",'')
    total_price=int(Price_selected) * int(Quantity_selected_by_user)
    print( "The product you choose is =",Product_name)
    print("The quantity you choose is =",Quantity_selected_by_user)
    print("The total_price is =$",total_price)


    # appending the product_name,Quantity_selected_by_user,unit_price,total_price in User_purchased dictionary
    User_purchased.append(Product_name)
    User_purchased.append(Quantity_selected_by_user)
    User_purchased.append(unit_price)
    User_purchased.append(total_price)

     #appending the whole dictionary User_purchased into a new dictionary total_User_purchased
    total_User_purchased.append(User_purchased)
    print("Your purchased items are",total_User_purchased)
    Dictionary[User_ID][3]=int(Dictionary[User_ID][3]) + int(User_Quantity)# Quantity will be added as it is purchased from manufacturers
    
    
    return total_price#returns total_price
    
        
def bill1 (total_User_purchased,total_price_including_vat,name,number):
    Price=0
    row_number=1
    if total_User_purchased==[]:
        print("Sorry! It seems like no purchase has been made")
    else:
       
        print("--------------------------------------------------------------------------------------------------------------------")
        print("\t\t\t\tGenereted Bill"+"\n")
        print("--------------------------------------------------------------------------------------------------------------------")
        print("Date: "+Date())
        print("Time: "+Time())
        print("Name of costumer:"+str(name)+"\n")
        print("Customer phone number:"+str(number)+"\n")
        print("\n")
        print("Laptop_id\t\tLaptop name\t\tQuantity\tUnit_Price\tTotal_Price")
        print(".........................................................................................................................................")
        for item in total_User_purchased:#iterates through the dictionary
            print(str(row_number)+"\t\t\t"+str(item[0])+"\t\t"+str(item[1])+"\t\t"+str(item[2])+"\t\t$"+str(item[3]))
            row_number +=1 
            Price += int(item[3])
            print("\n")
        total_price_including_vat=float((vat_rate)*Price)#Defining total_price_including_vat
        print("\n")
        print(".................................................................................................................................")
        print("\t\t\t\t\t\t\t\t\tTotal_price=$"+str(Price))
        print("\t\t\t\t\t\t\t\t\tGrand_Total_cost_including_vat=$"+ str(total_price_including_vat))


