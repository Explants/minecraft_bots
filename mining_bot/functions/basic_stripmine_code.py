def basic_movement(self):  
    block = self.bot.blockAtCursor(1)
    if block != None:
        self.bot.dig(block, False, False)
        self.bot.look(self.bot.entity.yaw, -0.7, True)
        block = self.bot.blockAtCursor(5)    
        self.bot.dig(block, False, False)
        diamond_check =  False
        return diamond_check

    else:
        self.bot.setControlState('forward', True)
        self.bot.waitForTicks(6)
        self.bot.clearControlStates()
        diamond_check = True
        return diamond_check