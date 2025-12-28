
from read import display
from operation import Date,Time,shipping,vat_rate
from read import Dictionary
import datetime


def invoice():
    laptop_file= open("d:/FOC/laptop.txt","w")
    for i in Dictionary.values():
        laptop_file.write(str(i[0])+","+str(i[1])+","+str(i[2])+","+str(i[3])+","+str(i[4])+","+str(i[5]))#converting all into string datatype
        laptop_file.write("\n")
    laptop_file.close()
    print(display())


def update(total_User_purchased,name,number):
    Price=0
    count=1
    file=open("d:/FOC/update.txt","w")#opens the txt file
    file.write("\t\t\t\tGenereted Bill"+"\n")
    file.write("Date:"+Date())
    file.write("\n")
    file.write("Time:"+Time())
    file.write("\n")
    file.write("Name of costumer:"+str(name)+"\n")
    file.write("Customer phone number:"+str(number)+"\n")
    file.write("\n")
    file.write("S.N\tLaptop name\tQuantity\tUnit_Price\tTotal_Price")
    file.write("\n")

    for i in range(len(total_User_purchased)):
        file.write(str(count)+"\t")
        count=count+1
        Price +=(total_User_purchased[i][3])
        for j in range(len(total_User_purchased[i])):
            file.write(str(total_User_purchased[i][j])+"\t\t")
        file.write("\n")
    file.write("....................................................................................")
    file.write("\t\t\t\t\t\t\t\tTotal_price=$"+str(Price))
    file.write("\n")
    Grand_total_cost=shipping(Price)#Calling shipping(Price) function
    file.write("\t\t\t\t\t\tGrand_Total_cost=$"+ str(Grand_total_cost))
    file.close()
    print("The txt fill is successfully updated")
   


def update2(total_User_purchased,total_price_including_vat,name,number):
    Price=0
    count=1
    file=open("d:/FOC/manufacture_purchase.txt","w")
    file.write("\t\t\t\t\t\tBill"+"\n")
    file.write("Date:"+Date())
    file.write("\n")
    file.write("Time:" +Time())
    file.write("\n")
    file.write("Name of costumer:"+str(name)+"\n")
    file.write("\n")
    file.write("Customer phone number:"+str(number)+"\n")
    file.write("\n")
    file.write("S.N\tLaptop name\tQuantity\tUnit_Price\tTotal_Price")
    file.write("\n")
    for i in range(len(total_User_purchased)):
        file.write(str(count)+"\t")
        count=count+1
        Price+= (total_User_purchased[i][3])     
        for j in range(len(total_User_purchased[i])):
            file.write(str(total_User_purchased[i][j])+"\t\t")
        file.write("\n")
    file.write("....................................................................................")
    file.write("\t\t\t\t\t\t\tTotal_price=$"+str(Price))
    file.write("\n")
    total_price_including_vat=float((vat_rate)*Price)
    file.write("\t\t\t\t\t\tGrand_Total_cost_including_vat=$"+ str(total_price_including_vat))
    file.close()
    print("The txt fill is successfully updated")
   
