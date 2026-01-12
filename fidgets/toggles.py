import time
from .base import FidgetBase

class Toggle(FidgetBase):
    def __init__(self, display, touch):
        super().__init__(display, touch)
        self.switches = [
            {'x': 60, 'y': 60, 'state': False, 'label': 'SW1'},
            {'x': 180, 'y': 60, 'state': False, 'label': 'SW2'},
            {'x': 60, 'y': 140, 'state': False, 'label': 'SW3'},
            {'x': 180, 'y': 140, 'state': False, 'label': 'SW4'},
            {'x': 120, 'y': 200, 'state': False, 'label': 'PUSH', 'type': 'button'}
        ]
        self.last_touch_time = 0

    def update(self):
        touch_data = self.touch.get_touch()
        now = time.ticks_ms()
        
        if touch_data and now - self.last_touch_time > 300:
            tx, ty = touch_data['x'], touch_data['y']
            for sw in self.switches:
                if abs(sw['x'] - tx) < 30 and abs(sw['y'] - ty) < 30:
                    sw['state'] = not sw['state']
                    self.last_touch_time = now
                    break

        self.display.fill(0)
        self.display.text("TOGGLE HEAVEN", 70, 20, 0xFFFF)
        
        for sw in self.switches:
            if sw.get('type') == 'button':
                color = 0x0F00 if sw['state'] else 0xF000
                self.display.fill_rect(sw['x'] - 30, sw['y'] - 15, 60, 30, color)
                self.display.text(sw['label'], sw['x'] - 20, sw['y'] - 4, 0xFFFF)
            else:
                # Draw switch
                self.display.rect(sw['x'] - 25, sw['y'] - 15, 50, 30, 0xFFFF)
                if sw['state']:
                    self.display.fill_rect(sw['x'], sw['y'] - 12, 22, 24, 0x07E0) # Green On
                else:
                    self.display.fill_rect(sw['x'] - 22, sw['y'] - 12, 22, 24, 0x7800) # Gray/Red Off
                self.display.text(sw['label'], sw['x'] - 15, sw['y'] + 20, 0xFFFF)
        
        self.display.show()
