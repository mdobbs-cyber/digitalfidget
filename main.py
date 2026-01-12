import machine
import time
from drivers.gc9a01 import GC9A01
from drivers.cst816s import CST816S
from fidgets.bubbles import BubblePop
from fidgets.spinner import Spinner
from fidgets.toggles import Toggle
from fidgets.elastic_ball import ElasticBall

# Hardware Config
# SPI: SCLK=6, MOSI=7, DC=2, CS=10, BL=3
spi = machine.SPI(1, baudrate=40000000, sck=machine.Pin(6), mosi=machine.Pin(7))
dc = machine.Pin(2, machine.Pin.OUT)
cs = machine.Pin(10, machine.Pin.OUT)
bl = machine.Pin(3, machine.Pin.OUT)

# I2C: SDA=4, SCL=5, INT=0, RST=1
i2c = machine.I2C(0, sda=machine.Pin(4), scl=machine.Pin(5), freq=400000)
touch = CST816S(i2c, int_pin=machine.Pin(0), rst_pin=machine.Pin(1))

# Initialize Display
display = GC9A01(spi, dc, cs, bl=bl)

# Fidget Modes
modes = [
    BubblePop(display, touch),
    Spinner(display, touch),
    Toggle(display, touch),
    ElasticBall(display, touch)
]
current_mode = 0

def next_mode():
    global current_mode
    current_mode = (current_mode + 1) % len(modes)
    modes[current_mode].reset()
    time.sleep_ms(300)

def main():
    global current_mode
    print("Digital Fidget Started")
    modes[current_mode].reset()
    
    last_gesture_check = 0
    
    while True:
        # Check for mode switch (Long press or Double Click or Swipe)
        gesture = touch.get_gesture()
        if gesture in [0x03, 0x04]: # Left or Right swipe
            next_mode()
        elif gesture == 0x0B: # Double Click
            next_mode()
            
        # Update current fidget
        modes[current_mode].update()
        
        # Small delay to prevent CPU hogging (though MicroPython is slow enough)
        time.sleep_ms(10)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
        # Fallback: display error on screen
        display.fill(0)
        display.text("ERROR:", 10, 10, 0xF800)
        display.text(str(e)[:20], 10, 30, 0xFFFF)
        display.show()
