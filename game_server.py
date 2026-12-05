# based off server-stateful.py
from xmlrpc.server import SimpleXMLRPCServer, SimpleXMLRPCRequestHandler
from player import Player
import random

class AnyPathHandler(SimpleXMLRPCRequestHandler):
    # accept any URL path, like Apache's WebServer
    rpc_paths = ()   

class GameServer:
    def __init__(self):
        self.gamestate = {}

    def AddPlayer(self, name, player):
        if name in self.gamestate:
            return False

        player["color"] = [random.randint(0, 255) for _ in range(3)]
        self.gamestate[name] = player
        return True

    def UpdateServerState(self, name, xcord, ycord):
        self.gamestate[name]["x"] = xcord
        self.gamestate[name]["y"]= ycord
        return self.gamestate

    def GetClientState(self):
        return self.gamestate

server = SimpleXMLRPCServer(("", 8888),
                            requestHandler=AnyPathHandler,
                            logRequests=False)

gameserver = GameServer()   
server.register_function(gameserver.UpdateServerState, "gameserver.UpdateServerState")
server.register_function(gameserver.GetClientState, "gameserver.GetClientState")
server.register_function(gameserver.AddPlayer, "gameserver.AddPlayer")

print("Server starting on port 8888 (stateful)")
server.serve_forever()