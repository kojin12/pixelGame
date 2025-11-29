from db import DataBase

users = DataBase("../../database/users.json")
collections = DataBase("../../database/collections.json")

class Card:
    def __init__(self,collection,model,background,rare,stats,ownerID,level,price):
        self.collection = collection
        self.model = model
        self.background = background
        self.rare = rare
        self.stats = stats
        self.ownerID = ownerID
        self.level = level
        self.price = price
        
    async def addCard(self):
        data = await users.openDB()
        coll = await collections.openDB()
        
        cardInfo = {
            "collections": self.collection,
            "model": self.model,
            "background": self.background,
            "rare": self.rare,
            "stats": self.stats,
            "ownerID": self.ownerID,
            "level": self.level,
            "price": self.price
        }
        
        idCard = 1
        
        if self.collection in coll:
            if int(coll[self.collection]["supply"]) > 0:
                idCard = ( int(coll[self.collection]["maxSupply"]) - int(coll[self.collection]["supply"]) ) + 1
                coll[self.collection]["supply"] = int(coll[self.collection]["supply"]) -1
        
                if str(self.ownerID) in data:
                    data[str(self.ownerID)]['cards'][f"{self.collection}_{idCard}"] = cardInfo
                    
                    await users.saveDB(data=data)
                    await collections.saveDB(data=coll)
                    
                    return {"status":"ok"}
        
        return {"status":"error"}

async def gradeCard(cardId, newStats,typeStats, userID):
    data = await users.openDB()


    if str(userID) in  data:
        if cardId in data[str(userID)]["cards"]: 
            data[str(userID)]["cards"][str(cardId)]["stats"][typeStats] = newStats
            
            await users.saveDB(data=data)
            
            return {"status":"ok"}
        
        
    return {"status":"error"}

