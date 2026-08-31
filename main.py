#bank account
#deposit money
#weidro money
#detals 
#update detals
#delete The account
import json
import random
import string
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from tzlocal import get_localzone_name





class bank:
    database='data.json'
    data=[]
    @staticmethod
    def __read():
        #database='data.json'
        try :
        
            if Path(bank.database).exists():
                with open(bank.database) as d:
                    bank.data=json.loads(d.read())
        except Exception as e:
            print("the Exception occor is :  ",e)
    @staticmethod
    def __update():
        with open(bank.database,'w') as c:
            c.write(json.dumps(bank.data,indent=4))

    @classmethod
    def __accountno(c):
        num1=random.choices(string.digits,k=4)
        num2=random.choices(string.digits,k=4)
        num3=random.choices(string.digits,k=4)
        id=num1+num2+num3
        random.shuffle(id) # That Can Return a list and a also a objot
        # so We need to retun a string so we can write 
        return "".join(id)

    def createaccount(s):
        customer={
            "name" : input("Enter You name : "),
            "age" : int(input("Enter Your Age : ")),
            "email" : input("Enter You Email : "),
            "pin" : int(input("Enter Your 4 number Pincode : ")),
            "accountno" : bank. __accountno(),
            "balance" : 0,
            "IFC Code" : "Chapri_bank_101"
        }
        if customer["age"] <18:
            print("Pless enter Your Proper age becouse the Under 18 Not Exceptable ")
            ag=int(input("Enter Your Proper age : (press 1 for exsit) : "))
            if ag > 18 :
                customer["age"]=ag
            else :
                return 
        if "@gmail.com" not in customer["email"]:
            print("Pless enter Your Proper email becouse the Not Have '@gmail.com'")
            em=input("Enter Your Proper email : (press 1 for exsit) : ")
            if em != "1" :
                customer["age"]=em
            else :
                print("k")
                return 
        if  customer["pin"] >999999 :
            print("your pin code is invalid")
            pin=int(input("Enter The proper pin : "))
            if pin < 999999 :
                customer["pin"]=pin
            else :
                return
        print("Your account create suscessfuly")
        print(f"\n {customer["name"]} your account detals is : ")
        for i in customer:
            print(f" {i} : {customer[i]} ")
        print("please note down your account number : ")
        bank.__read()
        bank.data.append(customer)
        bank.__update()
        input("Enter Any key For Exsit......")
    def deposit(s):
        accountno=input("Enter The Account Number : ")
        pin=int(input("Enter The Pin : "))
        bank.__read()
        index=0
        for i in bank.data:
            if i["accountno"] == accountno and i["pin"] == pin:
                money=int(input("Enter The deposit money : "))
                m=i["balance"]
                i["balance"]=m+money
                bank.data[index]=i
                #print(bank.data)
                bank.__update()
                input("Enter Any key for exit........")
                return
            index+=1
    def  withdrow(s):
        accountNo=input("Enter Your Account Number : ")
        pin=int(input("Enter The Pin : "))
        bank.__read()
        for i in bank.data:
            if i["accountno"] == accountNo and i["pin"] == pin:
                print("your bank Detals Is : \n")
                print(i)
                print(f"your Corrent balance is : {i["balance"]}")
                m=i["balance"]
                money=int(input("Enter The Money for widrow : "))
                if money > m :
                    print(f" Not have affeceant Monay in your account Corrent balance is {i["balance"]}")
                    return
                else :
                    i["balance"]=m-money
                    print("your Monay seccesfully add ")
                    bank.__update()
                    input("Enter Any key for exit........")
                    return
        print("your account not have in your bank")
            
    def details(s):
        accountNo=input("Enter Your Account Number : ")
        pin=int(input("Enter The Pin : "))
        bank.__read()
        for i in bank.data:
            if i["accountno"] == accountNo and i["pin"] == pin:
                print("your bank Detals Is : \n")
                print("name : ",i["name"])
                print("Age : ",i["age"])
                print("email : ",i["email"])
                print("pin : ",i["pin"])
                print("Account No : ",i["accountno"])
                print("Balance : ",i["balance"])
                print("IFC Code : ",i["IFC Code"])
                input("Enter Any key for exit........")
                return
    def delete(s):
        print()
        print("now delete ytour account :")
        accountNo=input("Enter Your Account Number : ")
        pin=int(input("Enter The Pin : "))
        bank.__read()
        index=0
        for i in bank.data:
            if i["accountno"] == accountNo and i["pin"] == pin:
                del bank.data[index]
                bank.__update()
                print("Your account delete susseffuly")
                input("Enter Any key for Exit......")
                return
            index+=1
        print("Your Account Not have in your Bank")
    def updating(s):
        print("update Your account detals : ")
        accountNo=input("Enter Your Account Number : ")
        pin=int(input("Enter The Pin : "))
        bank.__read()
        index=0
        for i in bank.data:
            if i["accountno"] == accountNo and i["pin"] == pin:
                print("-"*40)
                print("Wath is you want to update : ")
                print("1.name\n2.gmail\n3.pin\n4.for all")
                print("-"*40)
                res=int(input("Enter You Your responce : "))
                if res ==1 :
                    i["name"]=input("Enter Your Name : ")
                    bank.data[index]=i
                    bank.__update()
                    return
                if res ==2 :
                    g=input("Enter Your Email : ")
                    if "@gmail.com" not in g:
                        print("your gmail Id Is Invalid....")
                        print("Plese enter The Proper Gmail (@gmail.com) : ")
                        g=input("Enter Your Email : ")
                        if "@gmail.com" not in g:
                            print("Invalid Gmail")
                            return
                    i["email"]=g
                    bank.data[index]=i
                    bank.__update()
                    print("Your Gmail Will be Updated....")
                    return
                if res ==3 :
                    pin=int(input("Enter Your yor new pin : "))
                    if pin >= 999999:
                        print("The Pin Mast Be Less 7 caracter")
                        pin=int(input("Enter Your yor new pin : "))
                        if pin >= 999999:
                            print("Invalid Pin")
                            return
                    else:
                        i["pin"]=pin
                    bank.data[index]=i
                    bank.__update()
                    return
                if res == 4 :
                    i["name"]=input("Enter Your Name : ")
                    g=input("Enter Your Email : ")
                    if "@gmail.com" not in g:
                        print("your gmail Id Is Invalid....")
                        print("Plese enter The Proper Gmail (@gmail.com) : ")
                        g=input("Enter Your Email : ")
                        if "@gmail.com" not in g:
                            print("Invalid Gmail")
                            return
                        
                        
                        
                    i["email"]=g
                    bank.data[index]=i
                    
                    print("Your Gmail Will be Updated....")
                    
                    pin=int(input("Enter Your yor new pin : "))
                    if pin >= 999999:
                        print("The Pin Mast Be Less 7 caracter")
                        pin=int(input("Enter Your yor new pin : "))
                        if pin >= 999999:
                            print("Invalid Pin")
                            return
                    else:
                        i["pin"]=pin
                    bank.data[index]=i
                    bank.__update()
                    return
                else :
                    print("<<<<<<<<< Invalid Responce >>>>>>>>")
                    return
        index+=1
    @classmethod
    def __TransactionNO(c):
        
        with open("incre.txt", "r+") as e: # fast data read abd wrote both option a khulbo
            i = int(e.read()) # The fast data  read Koebe tar por integer a convart korbo
            i += 1 # then ote 1 incress korbo
    
            e.seek(0) # seek help kora curser take akdom fast a niya aste
            
            e.truncate()
            e.write(str(i))

            return f"TXN{i:06d}"
    def TransforMoney(s):
        print("_"*40)
        print("Enter The account detals : ")
        print("_"*40)
        accountNo=input("Enter Your Account Number : ")
        pin=int(input("Enter The Pin : "))
        bank.__read()
        index=0
        for i in bank.data:
            if i["accountno"] == accountNo and i["pin"] == pin:
                taccount=input("Enter The accoutn Numbner To Transfor data : ")
                tifc=input("Enter The bank IFC code : ")
                Hname=input("Enter The accout holdar name : ")

                money=int(input("Enter The money You can send : "))
                print("~"*40)
                j=int(input("are you sure to Transfar money\n(Enter 1 For send money)\n(Enter 0 For back)\nEnter The responce : "))
                if j==0:
                    return
                elif j>1:
                    return
                if money > i["balance"]:
                    print("have not effecent  Money In you bank")
                    return
                else:
                    tt=[]
                    local_zone = get_localzone_name()
                    current_time = datetime.now(ZoneInfo(local_zone))
                    database='onlineTransactiondata.json'
                    t={
                        "name" : i["name"],
                        "to" : Hname,
                        "IFC CODE" : tifc,
                        "Transaction id" : bank. __TransactionNO(),
                        "account NO " : taccount,
                        "Place" : str(local_zone),
                        "date" : str(current_time)
                    }
                    try :
                    #tt.append(t)
                        with open(database,'r+') as c:
                        
                            tt=json.loads(c.read())
                            tt.append(t)
                            c.write(json.dumps(tt,indent=4))
                        print("Money Transfor sussesfully")
                    except Exception as e:
                        print("The Exception is : ",e)
        else:
            print("Your account not have In your system...............")
    def history(s):
        print("="*40)
        print("if You Chak History")
        print("Enter 1 For Chack using Transaction Id\nEnter 2 for chak all History of Transaction\nEnter 3 for sharch any Particuler name")
        res=int(input("Enter Your Responces : "))
        print("="*40)
        tid=input("Enter The Transaction Id : ")
        database='onlineTransactiondata.json'
        tt=[]
        try :
            #tt.append(t)
            with open(database,'r+') as c:
            
                tt=json.loads(c.read())
                    
        except Exception as e:
            print("The Exception is : ",e)
        if res== 1:
            
                for data in tt:
                    if data["Transaction id"] in tid:
                        print(data)
                        break
                    
        if res==2 :
            name=input("Enter Your name : ")
            for data in tt:
                if dada["name"] in name :
                    print(data)
                    
        if res ==3 :
            name=input("Enter Your name : ")
            for data in tt:
                if dada["to"] in name :
                    print(data)


    















user=bank()
print(".................WElcome To Chapri bank ..................")

while True :
    print("="*40)
    print("press 1 for creating an account")
    print("enter 2 for deposit money")
    print("Enter 3 for  withdrow Money")
    print("press 4 for details")
    print("press 5 Transfer Money")
    print("press 6 Transaction History")
    print("Enter 8 fore updating detals")
    print("Enter 9 for Deletion your account")
    print("Enter 0 For End The Program")
    print("="*40)
    res=int(input("Enter Yor responce : "))
    print("-"*40)     
    match res:
        case 1:
            user.createaccount()
    #https://youtu.be/_aWbUudZ5Yo?si=fOpK8cU96LWa6LK3&t=37599
        case 2:
            user.deposit()
        case 3 :
            user.withdrow()
        case 4:
            user.details()
        case 9 :
            user.delete()
        case 8 :
            user.updating()
        case 5 :
            user.TransforMoney()
        case 6:
            user.history()
            
        case 0 :
            exit()
    

