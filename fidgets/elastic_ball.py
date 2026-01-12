import math
import random
from .base import FidgetBase

class ElasticBall(FidgetBase):
    def __init__(self, display, touch):
        super().__init__(display, touch)
        self.x = 120.0
        self.y = 120.0
        self.vx = 5.0
        self.vy = 3.0
        self.radius = 20
        self.grabbed = False
        self.color = 0x07E0 # Green
        self.center_x = 120
        self.center_y = 120
        self.boundary_r = 110 # Slightly less than 120 for padding

    def update(self):
        touch_data = self.touch.get_touch()
        
        if touch_data:
            tx, ty = touch_data['x'], touch_data['y']
            dist = math.sqrt((tx - self.x)**2 + (ty - self.y)**2)
            
            if dist < self.radius + 10:
                self.grabbed = True
                self.vx = tx - self.x
                self.vy = ty - self.y
                self.x = tx
                self.y = ty
            else:
                self.grabbed = False
        else:
            self.grabbed = False

        if not self.grabbed:
            # Physics update
            self.x += self.vx
            self.y += self.vy
            
            # Boundary check for circular screen
            dist_from_center = math.sqrt((self.x - self.center_x)**2 + (self.y - self.center_y)**2)
            
            if dist_from_center + self.radius > self.boundary_r:
                # Bounce: reflect velocity vector
                # Normal vector from center to ball
                nx = (self.x - self.center_x) / dist_from_center
                ny = (self.y - self.center_y) / dist_from_center
                
                # Dot product of velocity and normal
                dot = self.vx * nx + self.vy * ny
                
                # Reflect: v = v - 2*(v.n)*n
                self.vx = (self.vx - 2 * dot * nx) * 0.9 # Friction on bounce
                self.vy = (self.vy - 2 * dot * ny) * 0.9
                
                # Push back into bounds
                self.x = self.center_x + nx * (self.boundary_r - self.radius)
                self.y = self.center_y + ny * (self.boundary_r - self.radius)

            # Air friction
            self.vx *= 0.99
            self.vy *= 0.99
            
            # Gravity? Maybe not for a fidget, but let's add a tiny pull to center
            # self.vx += (self.center_x - self.x) * 0.01
            # self.vy += (self.center_y - self.y) * 0.01

        # Draw
        self.display.fill(0)
        self.display.text("BOUNCY BALL", 80, 20, 0xFFFF)
        
        # Draw boundary
        self._draw_circle(self.center_x, self.center_y, self.boundary_r, 0x3333)
        
        # Draw ball
        self._fill_circle(int(self.x), int(self.y), self.radius, self.color if not self.grabbed else 0xF800)
        
        self.display.show()

    def _draw_circle(self, x0, y0, r, c):
        for deg in range(0, 360, 5):
            rad = math.radians(deg)
            self.display.pixel(int(x0 + math.cos(rad) * r), int(y0 + math.sin(rad) * r), c)

    def _fill_circle(self, x0, y0, r, c):
        for y in range(-r, r + 1):
            try:
                width = int((r**2 - y**2)**0.5)
                self.display.hline(x0 - width, y0 + y, width * 2, c)
            except: pass

    def reset(self):
        super().reset()
        self.x, self.y = 120, 120
        self.vx = random.uniform(-5, 5)
        self.vy = random.uniform(-5, 5)
