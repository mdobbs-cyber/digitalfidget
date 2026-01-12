class FidgetBase:
    def __init__(self, display, touch):
        self.display = display
        self.touch = touch
        self.width = display.width
        self.height = display.height
        
    def update(self):
        """Called every frame to update state and draw."""
        pass
        
    def handle_touch(self, touch_data):
        """Called when a touch is detected."""
        pass
        
    def reset(self):
        """Called when switching TO this fidget."""
        self.display.fill(0)
        self.display.show()
