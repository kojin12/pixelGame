from db import DataBase

coll = DataBase("../../database/collections.json")

class Collection:
    def __init__(self, name:str, supply:int, rars:list, char:str, background:list):
        self.name = name
        self.supply = supply
        self.rars = rars
        self.char = char
        self.background = background
        
    async def createCollections(self):
        data = await coll.openDB()
        
        
        collectionsData = {
            "name":self.name,
            "supply":self.supply,
            "maxSupply": self.supply,
            "rars":self.rars,
            "char":self.char,
            "background":self.background 
        }
        
        data[self.name] = collectionsData
        
        await coll.saveDB(data=data)
        
        return {"status":"ok"}
