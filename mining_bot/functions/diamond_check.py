def diamond_check(self, check):
    if check:
        from math import pi
        directions = [(pi / 2), (-pi / 2 )]
        old_yaw = self.bot.entity.yaw
        old_pitch = self.bot.entity.pitch
        for direction in directions:
            for _ in range(1,3):
                pitch = direction if _ == 2 else 0
                yaw = self.bot.entity.yaw + direction if _ == 1 else self.bot.entity.yaw
                self.bot.look(yaw, pitch, True)
                block = self.bot.blockAtCursor(2)
                if block:
                    if block.displayName == 'Deepslate Diamond Ore':
                        self.bot.dig(block, False, False)
                        self.bot.waitForTicks(21)
                        self.bot.look(yaw, -1)   
                        block = self.bot.blockAtCursor(5)  
                        self.bot.waitForTicks(21)           
                        self.bot.dig(block, False, False)
                        self.bot.setControlState('forward', True)
                        self.bot.waitForTicks(100)
                    else:
                        self.bot.look(old_yaw, old_pitch, True)
                else:
                    self.bot.look(old_yaw, old_pitch)
                    