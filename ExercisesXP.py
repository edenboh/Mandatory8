#ex1
class Currency:
    def __init__(self, currency, amount):
        self.currency = currency
        self.amount = amount

    def __str__(self):
        return f"{self.amount} {self.currency}s"

    def __int__(self):
        return int(self.amount)

    def __repr__(self):
        return f"'{self.amount} {self.currency}s'"
    
    def __add__(self,nb):
        if isinstance(nb,int):
            return self.amount+int(nb)
        elif isinstance(nb,Currency):
            if(self.currency!=nb.currency):
                raise TypeError(f"Cannot add between Currency type {self.currency} and{nb.currency}")
            else:
                return self.amount+nb.amount
        
    
    def __iadd__(self,nb):
        if isinstance(nb,int):
            self.amount=self.amount+nb 
            return self
        elif isinstance(nb,Currency):
            if(self.currency!=nb.currency):
                raise TypeError(f"Cannot add between Currency type {self.currency}and{nb.currency}")
            else:
                self.amount=self.amount+nb.amount 
                return self
    
    



c1 = Currency('dollar', 5)
c2 = Currency('dollar', 10)
c3 = Currency('shekel', 1)
c4 = Currency('shekel', 10)

print(c1)
print(int(c1))
print(repr(c1))
print(c1 + 5)
print(c1 + c2)
print(c1)
c1 += 5
print(c1)
c1 += c2
print(c1)
#print(c1 + c3)


#exo3
import string
import random
myString=string.ascii_letters
randomCharacter=""
for i in range(5):
    randomNumber=random.randint(0,len(myString) - 1)
    myLetter=myString[randomNumber]
    randomCharacter=randomCharacter+myLetter

print(randomCharacter)


#exo4
import datetime
def getCurrentDate():
    x = datetime.datetime.now()
    print(x)
getCurrentDate()

#exo5
def timeBeforeJanuaryFirst():
    today = datetime.datetime.now()
    januaryFirst = datetime.datetime(today.year + 1, 1, 1)
    delta=januaryFirst-today
    return delta
print(timeBeforeJanuaryFirst())
#exo6
def minutesLived(birthDate):
    today = datetime.datetime.now().date()
    birthDate = datetime.datetime.strptime(birthDate, "%Y-%m-%d").date()
    delta = today - birthDate
    minutes = delta.total_seconds() / 60
    return minutes
minutes = minutesLived("2003-03-11")
print(f"You have lived for {minutes} minutes.")

#exo7
from faker import Faker
fake = Faker()
users=[]
def addUsers():
    for i in range(6):
        myDicti={"name":fake.name(),
     "address":fake.address()
        ,  "language_code":fake.language_code()}
        users.append(myDicti)
addUsers()
print(users)
