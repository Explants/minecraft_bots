from javascript import once, Once, off, AsyncTask, require, On
from utils.vector_conversion import vec3_to_dict, vec3_to_str
from math import pi
from functions.basic_stripmine_code import basic_movement
from functions.get_to_diamonds import get_to_level
from functions.lava_escape import lava_escape
from functions.diamond_check import diamond_check
mineflayer = require('mineflayer')
mineflayer_pathfinder = require('mineflayer')
vec3 = require('vec3')

server = 'localhost'
port = 3000

class mine_bot():
    def __init__(self, bot_name):
        self.bot_args = {
            'username' : bot_name,
            'host' : server,
            'port' : 3000,
            'version' : '1.20',
            'hideErrors' : False
        }
        self.bot_name = bot_name
        self.start_bot()

    def get_to_level(self):
        yaw, pitch = 0, -13.50
        self.bot.look(yaw, pitch, True)
        position = self.bot.entity.position
        vector = vec3(position)
        while vector['y'] > -53:
            get_to_level(self)
    
    def strip_mine(self):
        done = False
        while True:    #TO-DO, Later this must be changed to be True until an item break event, then break loop
            if self.bot.health < 18 and done is not True:
                lava_escape(self)
                done = True
            else:
                check = basic_movement(self)
                diamond_check(self, check=check)

    def start_bot(self):
        self.bot = mineflayer.createBot(self.bot_args)
        self.start_mining()
    
    def start_mining(self,):
        @On(self.bot, 'spawn')
        def mine_down(this):
            self.get_to_level()
            self.strip_mine()

test_bot = mine_bot('mining_bot2')