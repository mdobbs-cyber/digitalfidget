import math
import time
from .base import FidgetBase

class Spinner(FidgetBase):
    def __init__(self, display, touch):
        super().__init__(display, touch)
        self.angle = 0
        self.velocity = 0
        self.last_touch_angle = None
        self.friction = 0.98
        self.center_x = 120
        self.center_y = 120
        self.radius = 80

    def get_angle(self, x, y):
        return math.atan2(y - self.center_y, x - self.center_x)

    def update(self):
        touch_data = self.touch.get_touch()
        
        if touch_data:
            current_angle = self.get_angle(touch_data['x'], touch_data['y'])
            if self.last_touch_angle is not None:
                # Calculate angular delta
                diff = current_angle - self.last_touch_angle
                # Handle wrap around
                if diff > math.pi: diff -= 2 * math.pi
                if diff < -math.pi: diff += 2 * math.pi
                self.velocity = diff * 5 # Sensitivity
            self.last_touch_angle = current_angle
        else:
            self.last_touch_angle = None
            self.velocity *= self.friction
            if abs(self.velocity) < 0.01:
                self.velocity = 0
        
        self.angle += self.velocity
        
        # Draw
        self.display.fill(0)
        self.display.text("FIDGET SPINNER", 65, 20, 0xFFFF)
        
        # Draw outer ring
        self._draw_circle(self.center_x, self.center_y, self.radius, 0x4444)
        
        # Draw spinner "wings"
        for i in range(3):
            a = self.angle + (i * 2 * math.pi / 3)
            wx = int(self.center_x + math.cos(a) * self.radius)
            wy = int(self.center_y + math.sin(a) * self.radius)
            self._fill_circle(wx, wy, 25, self.display.color565(200, 50, 50))
            
        # Draw center
        self._fill_circle(self.center_x, self.center_y, 30, 0xAAAA)
        
        self.display.show()

    def _draw_circle(self, x0, y0, r, c):
        for y in range(-r, r + 1):
            x = int((r**2 - y**2)**0.5)
            self.display.pixel(x0 + x, y0 + y, c)
            self.display.pixel(x0 - x, y0 + y, c)
            self.display.pixel(x0 + y, y0 + x, c)
            self.display.pixel(x0 + y, y0 - x, c)

    def _fill_circle(self, x0, y0, r, c):
        for y in range(-r, r + 1):
            try:
                width = int((r**2 - y**2)**0.5)
                self.display.hline(x0 - width, y0 + y, width * 2, c)
            except: pass # Out of bounds

    def reset(self):
        super().reset()
        self.velocity = 0
