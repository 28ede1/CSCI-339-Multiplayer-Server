#!/usr/local/bin/python

import xmlrpc.client, sys
from game import Game
import pygame

# specify server hostname as command line argument
# name = "http://"+sys.argv[1]+":8888"

# specific to a computer
host = sys.argv[1]
name = f"http://{host}:8888"

player_name = sys.argv[2]

server = xmlrpc.client.ServerProxy(name)

game = Game(server, player_name)
game.run()