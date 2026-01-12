# ESP32-2424S012 Digital Fidget

A multi-mode digital fidget toy built for the **ESP32-2424S012** (1.28" Round Cheap Yellow Display).

Transform your ESP32-C3 dev board into a satisfying interactive fidget device with multiple modes, physics simulations, and gesture-based navigation.

## ✨ Features

- **Circular Display Optimization**: Specifically designed for the 240x240 circular IPS screen.
- **Multiple Fidget Modes**:
  - 🔵 **Bubble Pop**: Satisfying grid of "poppable" bubbles that change color.
  - 🎡 **Infinite Spinner**: A high-friction virtual spinner with angular momentum.
  - 🎚️ **Toggle Heaven**: A collection of tactile-feel virtual switches and buttons.
  - 🏀 **Bouncy Ball**: A physics-based ball you can throw around the circular boundary.
- **Gesture Navigation**: Swipe left/right or double-tap to cycle through modes.
- **Native MicroPython**: Lightweight and fast performance using optimized drivers.

## 🛠️ Hardware Requirements

- **Model**: ESP32-2424S012 (ESP32-C3-MINI-1U)
- **Display**: 1.28" GC9A01 (SPI)
- **Touch**: CST816S (I2C)

## 🚀 Getting Started

### 1. Flash MicroPython
Ensure your board is flashed with a recent version of MicroPython for ESP32-C3. You can download it from [micropython.org](https://micropython.org/download/esp32c3/).

### 2. Upload Files
Upload the following structure to your board storage:
```text
/
├── drivers/
│   ├── gc9a01.py
│   └── cst816s.py
├── fidgets/
│   ├── bubbles.py
│   ├── spinner.py
│   ├── toggles.py
│   └── elastic_ball.py
└── main.py
```

### 3. Run
The device will automatically start `main.py` on boot.

## 🕹️ Controls
- **Swipe Left/Right**: Change fidget mode.
- **Double Tap**: Change fidget mode.
- **Touch/Drag**: Interact with the current fidget.

## 📜 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
