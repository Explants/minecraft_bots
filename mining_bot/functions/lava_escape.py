def lava_escape(self):
        from javascript import require
        import random
        from math import pi
        directions = [(pi / 2), (-pi / 2 )]
        vec3 = require('vec3')
        self.bot.setControlState('back', True)
        self.bot.waitForTicks(100)
        self.bot.clearControlStates()
        self.bot.look(0, -0.7, True)
        reference_block = self.bot.blockAtCursor()
        for _ in range(1,10):
            self.bot.setQuickBarSlot(_ - 1)
            item = self.bot.heldItem
            if item:
                if item['stackSize'] == 64 and item['displayName'] != 'Diamond':
                        break
        self.bot.placeBlock(reference_block, vec3(0, 1, 0))
        self.bot.placeBlock(self.bot.blockAtCursor(), vec3(0, 1, 0))
        number = random.randint(1,2) - 1
        direction = directions[number] + self.bot.entity.yaw
        self.bot.look(direction, 0 , False)
        for _ in range(1,10):
              self.bot.setQuickBarSlot(_ - 1)
              item = self.bot.heldItem
              if item:
                    self.bot.chat('Slot not empty')
                    if 'Pickaxe' in item['displayName']:
                        self.bot.chat('Is a pickaxe')
                        break