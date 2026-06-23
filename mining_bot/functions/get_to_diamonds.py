def get_to_level(self):
    yaw, pitch = 0, -13.50
    self.bot.look(yaw, pitch, True)
    block = self.bot.blockAtCursor(6)
    if block != None:
        self.bot.dig(block, True,)
    else:
        self.bot.chat('Cannot find block')
        self.bot.setControlState('forward', True)
        self.bot.clearControlStates()