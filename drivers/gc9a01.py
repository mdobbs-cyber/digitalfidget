import time
import ustruct
import framebuf
from micropython import const

# GC9A01 commands
_SWRESET = const(0x01)
_SLPOUT = const(0x11)
_COLMOD = const(0x3A)
_MADCTL = const(0x36)
_CASET = const(0x2A)
_PASET = const(0x2B)
_RAMWR = const(0x2C)
_DISPON = const(0x29)

class GC9A01(framebuf.FrameBuffer):
    def __init__(self, spi, dc, cs, rst=None, bl=None, width=240, height=240, rotation=0):
        self.spi = spi
        self.dc = dc
        self.cs = cs
        self.rst = rst
        self.bl = bl
        self.width = width
        self.height = height
        self.rotation = rotation
        
        self.buffer = bytearray(self.height * self.width * 2)
        super().__init__(self.buffer, self.width, self.height, framebuf.RGB565BE)
        
        self.init_display()

    def _write_command(self, cmd):
        self.dc.off()
        self.cs.off()
        self.spi.write(bytearray([cmd]))
        self.cs.on()

    def _write_data(self, data):
        self.dc.on()
        self.cs.off()
        self.spi.write(data)
        self.cs.on()

    def init_display(self):
        if self.rst:
            self.rst.on()
            time.sleep_ms(50)
            self.rst.off()
            time.sleep_ms(50)
            self.rst.on()
            time.sleep_ms(50)
            
        self._write_command(_SWRESET)
        time.sleep_ms(150)
        
        self._write_command(0xEF)
        self._write_command(0xEB)
        self._write_data(bytearray([0x14]))
        self._write_command(0xFE)
        self._write_command(0xEF)
        self._write_command(0xEB)
        self._write_data(bytearray([0x14]))
        self._write_command(0x84)
        self._write_data(bytearray([0x40]))
        self._write_command(0x85)
        self._write_data(bytearray([0xFF]))
        self._write_command(0x86)
        self._write_data(bytearray([0xFF]))
        self._write_command(0x87)
        self._write_data(bytearray([0xFF]))
        self._write_command(0x88)
        self._write_data(bytearray([0x0A]))
        self._write_command(0x89)
        self._write_data(bytearray([0x21]))
        self._write_command(0x8A)
        self._write_data(bytearray([0x00]))
        self._write_command(0x8B)
        self._write_data(bytearray([0x80]))
        self._write_command(0x8C)
        self._write_data(bytearray([0x01]))
        self._write_command(0x8D)
        self._write_data(bytearray([0x01]))
        self._write_command(0x8E)
        self._write_data(bytearray([0xFF]))
        self._write_command(0x8F)
        self._write_data(bytearray([0xFF]))
        self._write_command(0xB6)
        self._write_data(bytearray([0x00, 0x20]))
        self._write_command(0x36)
        self._write_data(bytearray([0x08])) # Memory Access Control
        self._write_command(0x3A)
        self._write_data(bytearray([0x05])) # 16-bit color
        
        # Optimization: More GC9A01 specific init sequences are often longer, 
        # but this is the minimum for many modules.
        
        self._write_command(_SLPOUT)
        time.sleep_ms(120)
        self._write_command(_DISPON)
        time.sleep_ms(20)

        if self.bl:
            self.bl.on()

    def show(self):
        self._write_command(_CASET)
        self._write_data(ustruct.pack(">HH", 0, self.width - 1))
        self._write_command(_PASET)
        self._write_data(ustruct.pack(">HH", 0, self.height - 1))
        self._write_command(_RAMWR)
        self._write_data(self.buffer)

    def color565(self, r, g, b):
        return (r & 0xf8) << 8 | (g & 0xfc) << 3 | b >> 3
