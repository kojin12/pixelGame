import json
import aiofiles

class DataBase:
    def __init__(self, path):
        self.path = path
        
    async def openDB(self):
        async with aiofiles.open(self.path, "r", encoding="utf-8") as f:
            data = await f.read()
            return json.loads(data)
        
        return data
    
    async def saveDB(self, data):
        async with aiofiles.open(self.path, "w", encoding="utf-8") as f:
            json_str = json.dumps(data, ensure_ascii=False, indent=4)
            await f.write(json_str)
