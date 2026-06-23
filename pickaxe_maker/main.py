from javascript import once, Once, off, AsyncTask, require, On
import time
from math import pi

mineflayer = require('mineflayer')
mineflayer_pathfinder = require('mineflayer-pathfinder')
mcdata = require('minecraft-data')(1.20)
vec3 = require('vec3')
wood_options = {
    'matching' : 46,
    'maxDistance' : 30,
    'count' : 8
} 

class pickaxe_getter():
    def __init__(self):
        self.bot_args = {
            'username': 'pickaxe_bot',
            'host' : 'localhost',
            'port' : 3000,
            'version' : '1.20',
            'hideErrors' : False
        }
        self.bot_name = 'pickaxe_bot'
        self.start_bot()
    
    def pathfind(self, goal):
        self.bot.pathfinder.setGoal(
            mineflayer_pathfinder.pathfinder.goals.GoalNear(
                goal['x'], goal['y'], goal['z'], 1
            )
        )
    # def pathfind(self, goal):
    #     self.bot.pathfinder.setGoal(
    #         mineflayer_pathfinder.pathfinder.goals.GoalNear(
    #             goal['x'], goal['y'], goal['z'], 1
    #         )
    #     )

    def start_bot(self):
        self.bot = mineflayer.createBot(self.bot_args)
        self.bot.loadPlugin(mineflayer_pathfinder.pathfinder)
        self.start_looking()
    
    def start_looking(self):
        time.sleep(20)
        @On(self.bot, 'spawn')
        def wood_scan():
            data = self.bot.findBlocks(wood_options)
            for coordinates in data:
                try:
                    self.pathfind(coordinates)
                except Exception as e:
                    pass
                block = self.bot.blockAt(coordinates)
                time.sleep(2)
                self.bot.lookAt(block.position.offset(0.5,0.5,0.5), True)
                time.sleep(2)
                self.bot.dig(block, True, False, timeout=50000)
                try:
                    self.pathfind(coordinates)
                except:
                    pass
                time.sleep(5)
        def craft():
            time.sleep(1)
            plank_craft = self.bot.recipesFor(23, None, 16, None)
            print(plank_craft)
            if plank_craft:
                self.bot.craft(plank_craft[0])
                self.bot.craft(plank_craft[0])
            print(self.bot.inventory.items())
            table_craft = self.bot.recipesFor(278, None, 1, None)
            if table_craft:
                self.bot.craft(table_craft[0])
            stick = self.bot.recipesFor(self.bot.registry.itemsByName.stick.id, None, 1, None)
            self.bot.equip(278, None)
            yaw, pitch = 0, -13.50
            self.bot.look(yaw, pitch)
            self.bot.placeBlock(self.bot.blockAtCursor(), vec3(0, 1, 0))
            if stick:
                self.bot.craft(stick[0])
            crafting_table = self.bot.findBlock({'matching' : self.bot.registry.blocksByName.crafting_table.id, 'maxDistance' : 30, 'count' : 1})
            print(self.bot.inventory.items())
            pickaxe = self.bot.recipesFor(779, None, 1, crafting_table)
            print(pickaxe)
            if pickaxe:
                self.bot.craft(pickaxe[0], 1, crafting_table)
        wood_scan()
        craft()

pick_bot = pickaxe_getter()