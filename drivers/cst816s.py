import time
from machine import Pin, I2C

class CST816S:
    def __init__(self, i2c, address=0x15, int_pin=None, rst_pin=None):
        self.i2c = i2c
        self.address = address
        self.int_pin = int_pin
        self.rst_pin = rst_pin
        
        self.reset()
        
    def reset(self):
        if self.rst_pin:
            self.rst_pin.off()
            time.sleep_ms(10)
            self.rst_pin.on()
            time.sleep_ms(50)
            
    def get_touch(self):
        try:
            # Register 0x02: Number of touch points
            # Register 0x03: Touch 1 status (bits 6-7: event), X position (bits 0-3)
            # Register 0x04: X position (bits 0-7)
            # Register 0x05: Touch 1 Y position (bits 0-3)
            # Register 0x06: Y position (bits 0-7)
            data = self.i2c.readfrom_mem(self.address, 0x02, 5)
            
            touch_points = data[0] & 0x0F
            if touch_points == 0:
                return None
            
            x = ((data[1] & 0x0F) << 8) | data[2]
            y = ((data[3] & 0x0F) << 8) | data[4]
            
            return {'x': x, 'y': y, 'points': touch_points}
        except Exception as e:
            # print("Touch read error:", e)
            return None

    def get_gesture(self):
        try:
            # Register 0x01: Gesture ID
            # 0x01: UP, 0x02: DOWN, 0x03: LEFT, 0x04: RIGHT, 0x05: CLICK, 0x0B: DOUBLE CLICK, 0x0C: LONG PRESS
            gest = self.i2c.readfrom_mem(self.address, 0x01, 1)[0]
            return gest
        except:
            return 0
