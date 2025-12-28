
Dictionary={}
def dictionary():
    
    ID=1
    file=open("D:/FOC/laptop.txt","r")
    for i in file:
        i=i.replace("\n","")
        Dictionary.update({ID:i.split(",")})
        ID+=1
    file.close()

    print(Dictionary)
dictionary()    

def display():
   
    print("---------------------------------------------------------------------------------------------------------------------------------------------------------------")
            
    print("id\tLaptop name\tCompany Name\tPrice\tQuantity\tGraphics\tRAM")
       
    print("-------------------------------------------------------------------------------------------------------------------------------------------------------------")

    file=open("d:/FOC/laptop.txt","r")
    a=1
    for line in file:
        print(a,"\t"+ line.replace(",","\t"))
        a=a+1
        print("------------------------------------------------------------------------------------------------------------------------------------------------------------------------")
    file.close()
    print("\n")
   
