import json
import random
import string
from pathlib import Path

class Bank:
    database = 'data.json'
    data = []

    try:
        if Path(database).exists():  
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("No such file exists.")
    except Exception as err:
        print(f"An exception occurred: {err}")

    @staticmethod
    def __update():
        with open(Bank.database, 'w') as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def __accountgenerate(cls):
        alpha   = random.choices(string.ascii_letters, k=3)
        num     = random.choices(string.digits, k=3)
        spchar  = random.choices("!@#$%", k=1)
        id_     = alpha + num + spchar
        random.shuffle(id_)
        return "".join(id_)

    def Createaccount(self):
        info = {
            "name":       input("Tell your name: "),
            "age":        int(input("Tell your age: ")),
            "email":      input("Tell your email: "),
            "pin":        int(input("Tell your pin (4 digits): ")),
            "accountNo.": Bank.__accountgenerate(),
            "balance":    0
        }

        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("Sorry, you cannot create an account.")
        else:
            Bank.data.append(info)
            Bank.__update()
            print("Account created successfully!")
            for k, v in info.items():
                print(f"  {k}: {v}")
            print("Please note down your account number.")

    def depositmoney(self):
        accountnumber = input("Please enter your account number: ")
        pin = int(input("Please enter your PIN: "))

        
        userdata = [i for i in Bank.data if i['accountNo.'] == accountnumber and i['pin'] == pin]

        
        if userdata == False:
            print("Sorry, no matching account found.")
        else:
            amount = int(input("How much do you want to deposit? "))
            if amount <= 0 or amount > 10000:
                print("Invalid amount Must be between 1 and 10000")
            else:
                userdata[0]['balance'] += amount
                Bank.__update()
                print(f"Deposited successfully New balance: {userdata[0]['balance']}")


    def withdrawmoney(self):
        accountnumber = input("Please enter your account number: ")
        pin = int(input("Please enter your PIN: "))

        
        userdata = [i for i in Bank.data if i['accountNo.'] == accountnumber and i['pin'] == pin]

        
        if userdata == False:
            print("Sorry data not found")
        else:
            amount = int(input("How much do you want to withdraw "))
            if amount < 0:
                print("Sorry you dont have that much money")
            
            
            else:
                userdata[0]['balance'] -= amount
                Bank.__update()
                print("Amount withdrew successfully")

    def showdetails(self):
        accountnumber = input("Please enter your account number: ")
        pin = int(input("Please enter your PIN: "))

        
        userdata = [i for i in Bank.data if i['accountNo.'] == accountnumber and i['pin'] == pin]

        
        if userdata == False:
            print("Sorry data not found")
        else:
            amount = int(input("How much do you want to withdraw "))
            if amount < 0:
                print("Sorry you dont have that much money")
            
            
            else:
                userdata[0]['balance'] -= amount
                Bank.__update()
                print("Amount withdrew successfully") 

    def showdetails(self):
        accountnumber = input("Please enter your account number: ")
        pin = int(input("Please enter your PIN: "))

        
        userdata = [i for i in Bank.data if i['accountNo.'] == accountnumber and i['pin'] == pin]

        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")
        

    
    def updatedetails(self):
        accountnumber = input("Please enter your account number: ")
        pin = int(input("Please enter your PIN: "))

        
        userdata = [i for i in Bank.data if i['accountNo.'] == accountnumber and i['pin'] == pin]

        if userdata == False:
            print("no such user found ")

        else:
            print("you cannot change the age, account number, balance")

            print("fill the details for change or leave it empty if no change")

            newdata = {
                "name": input("please tell new name or press enter : "),
                "email" : input("please tell your new Email or press enter to skip : "),
                "pin" : input("enter new Pin or press enter to skip : ")
            }

            if newdata["pin"] != "" and (not newdata["pin"].isdigit() or len(newdata["pin"]) != 4):
                print("Invalid PIN. Must be exactly 4 digits. Details not updated.")
                return

            newdata["name"]  = newdata["name"]  or userdata[0]["name"]
            newdata["email"] = newdata["email"] or userdata[0]["email"]
            newdata["pin"]   = int(newdata["pin"]) if newdata["pin"] else userdata[0]["pin"]


            newdata["age"]       = userdata[0]["age"]
            newdata["accountNo."] = userdata[0]["accountNo."]
            newdata["balance"]   = userdata[0]["balance"]


            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    userdata[0][i] = newdata[i]

            Bank.__update()
            print("details updated successfully")

    def delete(self):
        accountnumber = input("Please enter your account number: ")
        pin = int(input("Please enter your PIN: "))

        
        userdata = [i for i in Bank.data if i['accountNo.'] == accountnumber and i['pin'] == pin]

        if userdata == False : 
            print("sorry no such data exist")  
        else:
            check = input("press y if you actually want to delete the account or press n")
            if check =='n' or check =="N":
                print("bypassed")
            else:
                index = Bank.data.index(userdata[0])
                index.data.pop(index)
                print("account deleted successfully")
                Bank.__update()
            

user = Bank()

print("1. Create an account")
print("2. Deposit money")
print("3. Withdraw money")
print("4. Update details")
print("5. Delete account")

check = int(input("\nEnter your choice: "))

if check == 1:
    user.Createaccount()
if check == 2:
    user.depositmoney()
if check == 3:
    user.withdrawmoney() 
if check == 4:
    user.showdetails()
if check == 5:
    user.updatedetails()
if check == 6:
    user.delete() 