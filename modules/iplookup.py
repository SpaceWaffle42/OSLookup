import ipinfo

class IPLookup:
    def __init__(self, ip:str="8.8.8.8",ACCESS_TOKEN:str = None):
        self.ip = ip
        self.ACCESS_TOKEN = ACCESS_TOKEN

    def search(self):
        handler = ipinfo.getHandler(self.ACCESS_TOKEN)
        details = handler.getDetails(self.ip)

        return details.all

