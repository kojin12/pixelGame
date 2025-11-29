from db import DataBase

users = DataBase("../../database/users.json")

class User:
    def __init__(self, userID, userName):
        self.userID = userID
        self.userName = userName
        self.collections = {}
        self.balance = 0 
        
    async def addUser(self):
        data = await users.openDB()
        
        if str(self.userID) not in data:
            data[str(self.userID)] = {
                "name": self.userName,
                "collections": self.collections,
                "cards": {},
                "balance": self.balance
            }
            
            await users.saveDB(data=data)
            return {"status":"ok"}
        
        else:
            return {"status": "error"}
        
    async def getUser(self):
        data = await users.openDB()
        
        if str(self.userID) in data:
            return {"status":"ok","data":data[str(self.userID)]}
        else:
            return {"status": "error"}
        
    async def updateBalance(self, amount):
        data = await users.openDB()
        
        if str(self.userID) in data:
            data[str(self.userID)]["balance"] += amount
            
            await users.saveDB(data=data)
            
            return {"status":"ok"}
        else:
            return {"status": "error"}