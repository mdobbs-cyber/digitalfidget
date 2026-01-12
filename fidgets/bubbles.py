import random
import time
from .base import FidgetBase

class Bubble:
    def __init__(self, x, y, r, color):
        self.x = x
        self.y = y
        self.r = r
        self.base_r = r
        self.color = color
        self.base_color = color
        self.active = False
        self.timer = 0
        
    def draw(self, display):
        display.fill_rect(self.x - self.base_r - 2, self.y - self.base_r - 2, self.base_r * 2 + 4, self.base_r * 2 + 4, 0)
        c = self.color if not self.active else 0xFFFF
        # Note: framebuf doesn't have a native 'circle' fill, so we use rect or simple circles
        # For simplicity and speed in MicroPython framebuf, let's use small squares that look like dots if small, 
        # or implement a simple circle filler.
        self._fill_circle(display, self.x, self.y, self.r, c)
        
    def _fill_circle(self, display, x0, y0, r, c):
        for y in range(-r, r + 1):
            width = int((r**2 - y**2)**0.5)
            display.hline(x0 - width, y0 + y, width * 2, c)

    def check_hit(self, tx, ty):
        dist_sq = (self.x - tx)**2 + (self.y - ty)**2
        if dist_sq < (self.base_r + 5)**2:
            self.active = True
            self.r = self.base_r + 3
            self.timer = 5
            self.color = random.getrandbits(16)
            return True
        return False

    def update(self):
        if self.timer > 0:
            self.timer -= 1
            if self.timer == 0:
                self.active = False
                self.r = self.base_r

class BubblePop(FidgetBase):
    def __init__(self, display, touch):
        super().__init__(display, touch)
        self.bubbles = []
        rows = 4
        cols = 4
        spacing = 45
        offset = 50
        for r in range(rows):
            for c in range(cols):
                bx = offset + c * spacing
                by = offset + r * spacing
                # Only add if inside circular display bounds (mostly)
                if (bx-120)**2 + (by-120)**2 < 100**2:
                    self.bubbles.append(Bubble(bx, by, 15, display.color565(0, 150, 255)))

    def update(self):
        touch_data = self.touch.get_touch()
        if touch_data:
            for b in self.bubbles:
                if b.check_hit(touch_data['x'], touch_data['y']):
                    pass
        
        for b in self.bubbles:
            b.update()
            b.draw(self.display)
        
        self.display.show()

    def reset(self):
        self.display.fill(0)
        self.display.text("BUBBLE POP", 80, 10, 0xFFFF)
        self.display.show()
