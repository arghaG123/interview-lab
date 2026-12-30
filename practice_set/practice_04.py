from random import randint

class Train:

    def __init__(self,trainNo):
        self.trainNo = trainNo

    def book(self,fro,to):
        print(f"Ticket is booked for train no {self.trainNo} from {fro} to {to}")

    def getStatus(self):
        print(f"Train No : {self.trainNo} running on time")

    def getFare(self,fro,to):
        print(f"The fare of train :{self.trainNo} that running from {fro} to {to} fare is {randint(200,1500)}")

train = Train(78946)

train.book("Kolkata","Mumbai")
train.getStatus()
train.getFare("Kolkata","Mumbai")