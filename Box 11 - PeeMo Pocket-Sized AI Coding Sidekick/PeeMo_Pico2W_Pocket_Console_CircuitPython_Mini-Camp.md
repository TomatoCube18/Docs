## 🎮 PeeMo - Pico 2 / 2W Pocket Console - CircuitPython Mini-Camp



Last Updated: 25th Dec 2026

### Chapter 1:

#### 1.1: Introduction to CircuitPython Programming

In this mini-camp, we will learn **CircuitPython** using **PeeMo**, the **Pocket-Sized Pico 2 / 2W Console**, a handheld powered by the **Raspberry Pi Pico 2** family of board! This is a hands-on heavy, easy to follow guided workshop for **Python** users who are curious about **physical computing** & how Python could be used to build their very own games. If you've used Python before, you're already ahead! Now it's time to make your code interact with the real world: **Buttons**, a **colour LCD screen**, **digital sound**, **Grove accessories & sensors** such as a real **Wii Nunchuk** controller or a mini **OLED** screen, an **SD card**, and finally a real **game engine**.

By the end of this guide, you'll be able to program **PeeMo** to read all ten user buttons, draw text and shapes on the screen, play melodies through the speaker, save a high score to an SD card, and build your first little game with **picogame**, the game engine built into CircuitPython.

#### 1.2: What is CircuitPython?

**CircuitPython** is a version of Python designed to run on resource constrained device/microcontrollers class devices, aka, small computers embedded inside everyday devices. Developed by Adafruit, CircuitPython brings Python's simplicity into various maker friendly hardware projects.

##### 🔑 Key Features:

- Live coding: Just edit and save `code.py` to run your changes.
- No compiler or special toolchain needed.
- Strong hardware library support (buttons, displays, sound, sensors, SD cards...)

##### 🐍 CircuitPython vs Python

While the syntax is similar to standard Python 3, CircuitPython uses special modules to interact with various Hardware peripherals:

- `board` - pin mapping (e.g. `board.BUTTON_A`)
- `digitalio`, `keypad` - for buttons and simple I/O
- `displayio`, `audiobusio`, `synthio`, `busio`, `sdcardio` - screen, sound, sensors and storage (hold on to your horses, We will be looking at all of them)

##### 🕹️ ...and a Built-In Game Engine: picogame

Since **CircuitPython 11**, CircuitPython comes with a **game engine built in**: the **`picogame`** module, created by MakerClass. It draws sprites, text and backgrounds to the screen much faster than CircuitPython's general-purpose graphics can, which is what turns a "screen that shows things" into a "screen you can play games on". It is part of the official CircuitPython release, so you use it with a simple `import picogame`, just like `board` or `time`. We will delve more into it in Chapter 6, once you know the basics.

##### ✅ Good News: PeeMo Shows Up as a USB Drive

When you plug PeeMo in, it shows up on your computer as a USB drive called **`CIRCUITPY`**. Your program (`code.py`), your settings (`settings.toml`) and your libraries (the `lib` folder) are just files on that drive, so you can **drag and drop** them like any USB stick. [2.4](#2.4) walks you through it once.

#### 1.3: Meet PeeMo & Its Peripherals

Everything on PeeMo is already wired to a fixed predefined pin on the Pico 2 / 2W, so there is no breadboard wiring to get wrong, you just address the right pin in code. CircuitPython's **PeeMo board definition** also gives every pin a **friendly name**, so you never have to remember GPIO numbers. Here is the full pin map of the device:

| Peripheral                | Pico 2 / 2W Pin(s)                          | Name in `board`                                   |
| ------------------------- | ---------------------------------------- | ------------------------------------------------- |
| **LCD screen** (ST7789)   | `GP2` SCK, `GP3` MOSI, `GP1` CS, `GP7` DC, `GP6` RESET | `board.DISPLAY` (already set up for you)  |
| **D-pad Up / Down**       | `GP17` / `GP18`                          | `board.BUTTON_UP` / `board.BUTTON_DOWN`           |
| **D-pad Left / Right**    | `GP16` / `GP19`                          | `board.BUTTON_LEFT` / `board.BUTTON_RIGHT`        |
| **Button A / B**          | `GP28` / `GP27`                          | `board.BUTTON_A` / `board.BUTTON_B`               |
| **Button X / Y**          | `GP26` / `GP22`                          | `board.BUTTON_X` / `board.BUTTON_Y`               |
| **Start / Menu**          | `GP21` / `GP20`                          | `board.BUTTON_START` / `board.BUTTON_MENU`        |
| **I²S Speaker**           | `GP14` BCLK, `GP15` LR, `GP13` DATA      | `board.I2S_BCLK`, `board.I2S_WS`, `board.I2S_DIN` |
| **I²C Grove socket**      | `SDA = GP4`, `SCL = GP5`                 | `board.SDA`, `board.SCL`, `board.I2C()`           |
| **microSD card slot**     | `GP10` SCK, `GP11` MOSI, `GP8` MISO, `GP9` CS, `GP12` Card Detect | `board.SD_SCK`, `board.SD_MOSI`, `board.SD_MISO`, `board.SD_CS`, `board.SD_CARD_DETECT` |

![1.3.1 - Console_Pinout](assets/1.3.1%20-%20Console_Pinout.png)

> 💡 Note:
> Keep this table handy. Whenever a chapter says `board.BUTTON_A`, it is talking about one of the pins above. You can always use the raw name too (`board.GP28`), both point at the same pin.

#### 1.4: Meet the Raspberry Pi Pico 2 / 2W & PeeMo's Rear Side

PeeMo's "brain" is an off-the-shelf **Raspberry Pi Pico 2 / 2W** development board. Small, cheap and seriously capable:

- An **RP2350** microcontroller with two **Arm Cortex-M33** cores running at **150 MHz**
- **520 KB** of SRAM and **4 MB** of flash storage
- (Only on the **Pico 2W** board)**Wi-Fi** and **Bluetooth** radios on board (your gateway to multiplayer and IoT later!)
- A **micro-USB** connector for power, flashing, the `CIRCUITPY` drive and the serial console

Every PeeMo peripheral is wired to a fixed pin (see §1.3), but it is worth knowing what's on PeeMo's **rear side**.

##### 🔄 Flip PeeMo Over: The Rear Side

Turn PeeMo face down, with the micro-USB opening towards you, and you will find:

![1.4.1 - PeeMo_Rear](assets/1.4.1%20-%20PeeMo_Rear.png)

| # | Part | What it does |
| --- | --- | --- |
| **(i)** | **Power switch** (ON / OFF) | Turns PeeMo on and off when it runs on **batteries**. |
| **(ii)** | **Battery box** (3x AAA) | Holds three **AAA** batteries, so PeeMo can go anywhere without a cable. |
| **(iii)** | **RESET button** (left spring button) | **Restarts PeeMo completely**, exactly like unplugging and replugging the USB cable, without touching the cable. The bare Pico 2 / 2W has no reset button of its own, so PeeMo adds one for you. |
| **(iv)** | **BOOTSEL button** (right spring button) | Presses the Pico 2 / 2W's **BOOTSEL** button for you. Held while PeeMo starts, it puts the Pico into **firmware update mode**: it appears on your computer as a drive called **`RP2350`**, and you can drag a new firmware file onto it (that's how we install CircuitPython in §2.2). Once your program is running, it does nothing. |
| **(v)** | **micro-USB** connector | The Pico 2 / 2W's USB port: power, the `CIRCUITPY` drive and the serial console, all through one cable. |
| **(vi)** | **Onboard LED** (on the Pico 2 / 2W) | A small green LED inside PeeMo, right **next to the micro-USB connector**. You can see it by looking straight into the USB opening, and it is bright enough to **glow through the opening**. We blink it in §2.5. |

> 💡 Note:
> The two **spring buttons** work like **MENU** and **START** on the front: press the round tip at the end of each slot.

##### 🔁 Two Ways to Restart

| Restart | How | What happens |
| ------- | --- | ------------ |
| **Soft reboot** | Press **`Ctrl+D`** in the serial console (Thonny) | Quickly restarts your `code.py`. Handy while you're coding. |
| **Full restart** | Press PeeMo's **RESET** button | Restarts **everything** from scratch, like replugging the cable. Use it when PeeMo is stuck, or after changing settings that are only read at start-up (like the SD card setting in §8.3). |

> 💡 Note:
> Pressing **RESET** also disconnects the `CIRCUITPY` drive from your computer for a moment. Save your files first, and don't worry if your computer complains that the drive was "not ejected properly".

##### 💡 About the Onboard LED

On the "W" version of the Pico, the onboard LED is not wired to the RP2350 directly, it is controlled through the **wireless chip**. You don't need to care about that, CircuitPython hides it behind the name `board.LED`.

Two handy habits for the whole camp:

- **Code acting weird? Press `Ctrl+D`** in the serial console for a clean restart. **PeeMo stuck?** Press the **RESET** button.
- **Need to re-flash or recover PeeMo?** Hold **BOOTSEL**, press and release **RESET**, then release **BOOTSEL**. The `RP2350` drive appears.



### Chapter 2:

#### 2.1: CircuitPython Quick Start Guide with Thonny IDE

##### 2.1.1: 🧰 What You'll Need to get started:

- Your assembled **PeeMo** (with an installed Raspberry Pi Pico 2 / 2W)
- A **micro-USB** cable (a *data* cable, not charge-only)
- (Optional) **3x AAA batteries**, to play without a cable
- Thonny IDE (Download: https://thonny.org)
- **CircuitPython 11 for PeeMo**, a `.uf2` file [`PeeMo_Files`](PeeMo_Files/ReadMe.md)
- The **PeeMo Starter Pack** bundled with your kit [`TomatoCube_PeeMo_StarterPack`](assets/TomatoCube_PeeMo_StarterPack.zip), it contains a ready-made `settings.toml` and the picogame helper libraries for the `lib` folder
- (Chapter 4 onwards) the official latest [CircuitPython Library Bundle](https://circuitpython.org/libraries), **Bundle for Version 11.x**
- (Chapter 7, optional) a **Wii Nunchuk** and TomatoCube's **Ketchup Pack #09 - I²C 0.91" OLED + Wii Nunchuck** (comes with a Grove to Grove cable)
- (Chapter 8) a **microSD card**, formatted as **FAT or FAT32**

#### 2.2: 🚀 Install CircuitPython 11 on PeeMo

The Pico family is the easiest board in the world to flash: firmware is a single `.uf2` file you **drag and drop**, no installer needed.

1. **Plug** PeeMo into your computer, and **flip it over** to the rear side (§1.4).
2. Press and **hold PeeMo's BOOTSEL button** (the right spring button, part **(iv)** in §1.4).
3. While still holding BOOTSEL, **press and release PeeMo's RESET button** (the left spring button).
4. Release **BOOTSEL**. A new drive called **`RP2350`** appears on your computer.
5. **Drag the CircuitPython 11 for PeeMo `.uf2` file** onto the `RP2350` drive.

> 💡 Note:
> The classic Pico way works too: **unplug** PeeMo, **hold BOOTSEL** while you **plug the USB cable back in**, then release BOOTSEL.

✅ The drive disappears by itself (that's normal!), PeeMo restarts, and a few seconds later:

- the **screen lights up** with CircuitPython's startup text, and
- a new drive called **`CIRCUITPY`** appears on your computer.

> 💡 Note:
> Use the **CircuitPython 11 for PeeMo** file, not the plain "Raspberry Pi Pico 2 / 2W" download from circuitpython.org. Both are the same CircuitPython 11 (picogame included), but every CircuitPython download is made for one specific board. Only the PeeMo version knows about PeeMo's **various hardware**, its **friendly pin names** (like `board.BUTTON_A`) and its **SD card slot**.

#### 2.3: Connecting with Thonny

1. Plug PeeMo into your computer with the USB cable.
2. Open **Thonny IDE**.
3. Go to **Tools > Options > Interpreter** and set:
   - **Interpreter**: `CircuitPython (generic)`
   - **Port**: select the serial port for your board (e.g. *Pico 2 / 2W - CircuitPython CDC control*)
4. Click **OK**. The REPL console (`>>>`) at the bottom of Thonny is now talking to PeeMo.

To see every pin name your build exposes, type this into the REPL:

```python
import board
dir(board)
```

You should spot `BUTTON_A`, `DISPLAY`, `I2S_BCLK`, `SD_CS` and friends in the list.

> 💡 Note:
> Notice that whatever you type in the REPL **also appears on PeeMo's LCD screen**! CircuitPython mirrors its serial console onto the built-in display. Keep that in mind, it gives us a free "Hello World" on screen in §2.6.

#### 2.4: ⭐ Installing Libraries & Files on the `CIRCUITPY` Drive

Every file your console needs lives on the `CIRCUITPY` drive:

```bash
CIRCUITPY/
├── code.py          # your program - runs automatically
├── settings.toml    # PeeMo settings (button map, sound, SD card) - from the Starter Pack
└── lib/
    ├── picogame_game.mpy      # picogame helpers - from the Starter Pack
    ├── picogame_input.mpy
    ├── adafruit_display_text/ # libraries from the CircuitPython Bundle
    └── ...
```

To install a library:

1. Download and unzip the [CircuitPython Library Bundle](https://circuitpython.org/libraries) (**Bundle for Version 11.x**) and the **PeeMo Starter Pack** on your computer.
2. Open the `CIRCUITPY` drive in your file manager (Finder / File Explorer).
3. If there is no `lib` folder on `CIRCUITPY`, create one.
4. In the bundle's `lib/` folder, find the library a chapter asks for (a `.mpy` file, or a whole folder).
5. **Drag it into `CIRCUITPY/lib/`**.
6. Repeat whenever a new chapter needs a new library.

Do this **once right now** for the Starter Pack: copy its `settings.toml` to the **root** of `CIRCUITPY` (not into `lib`), and everything inside its `lib/` folder into `CIRCUITPY/lib/`.

> 💡 Note:
> `.mpy` files are pre-compiled libraries: smaller, faster to load, and they use less memory. If a library comes as a plain `.py` file, install it exactly the same way.

> ⚠️ Note:
> **Always "Eject" / "Safely Remove" `CIRCUITPY`** before unplugging PeeMo, just like a USB stick. Pulling the cable while a file is still being written can corrupt the drive.

#### 2.5: 👋🏻 Digital Output / Hello-World - Blinking the Onboard LED

Before we embark on the full journey, we will do a quick test to verify that both hardware and software are set up correctly. Let's start with the **Hello-World of the embedded world**: blinking the Pico 2 / 2W's onboard LED.

The LED is on the Pico 2 / 2W inside PeeMo, right **next to the micro-USB connector** (part **(vi)** in §1.4). Look straight into the USB opening on the rear, or just watch for its light glowing through the opening.

![2.5.1 - LED_Location](assets/2.5.1%20-%20LED_Location.png)

##### 📍 LED Pin Mapping

| PeeMo             | Pico 2 / 2W Pin                         |
| ----------------- | ------------------------------------ |
| Onboard Pico LED  | **`board.LED`** (`GP17` on Pico 2 & via the wireless chip on Pico 2W) |

🔧 In the code entry section of the `Thonny` IDE, insert the following code:

```python
import board
import digitalio
import time

# Configure the onboard LED as an output pin
led = digitalio.DigitalInOut(board.LED)
led.direction = digitalio.Direction.OUTPUT

while True:
    led.value = True    # Turn on LED
    time.sleep(0.5)
    led.value = False   # Turn off LED
    time.sleep(0.5)
```

##### 🧪 Key Functions:

- `digitalio.DigitalInOut()` - Access a digital pin of the MCU
- `Direction.OUTPUT` - Set the MCU pin as output
- `led.value = True/False` - Control the voltage on the pin, `True` is `HIGH` & `False` is `LOW`

Hit `F5` or the green Run button, and when Thonny asks where to save, choose **CircuitPython device** and name the file `code.py`. If everything works, the green LED on the Pico 2 / 2W should blink every half-second!

> 💡 Note:
> Because the onboard LED lives on the **wireless chip**, it can only be switched fully on or off. It cannot be dimmed with PWM.

##### ㊔ Naming Your Program File:

CircuitPython looks for a code file on the board to run. There are four options: `code.txt`, **`code.py`**, `main.txt` and `main.py`. CircuitPython looks for those files, in that order, and runs the first one it finds. While `code.py` is the recommended name, it is good to know the others exist.

#### 2.6: 👋🏻 Sending a Message to the User - Hello World (Serial Console **and** Screen)

One of the staples of programming is the **print statement**, a line that causes your code to output text:

`print("Hello, world!")`

These print statements need somewhere to display, that's the **serial console** (the REPL at the bottom of Thonny), which receives output from PeeMo over USB. On PeeMo you get a bonus: the same text is also shown **on the LCD**.

🔧 Insert the updated code:

```python
import board
import digitalio
import time

led = digitalio.DigitalInOut(board.LED)
led.direction = digitalio.Direction.OUTPUT

count = 0
while True:
    count += 1
    print("Hello, CircuitPython on PeeMo!", count)
    led.value = True
    time.sleep(0.5)
    led.value = False
    time.sleep(0.5)
```

Look at Thonny's console **and** at PeeMo's screen: the messages appear in both places.

##### 🧪 Key Functions

- `print()` - Pass textual information back to you through the REPL console (and the built-in screen)

The `print()` function is an indispensable debugging tool: it gives real-time feedback over USB with no extra hardware, letting you monitor input states and program flow to diagnose issues and verify logic.



### Chapter 3:

#### 3.1: Digital Input - Reading a Button

PeeMo has **ten** tactile push-buttons: a four-way D-pad, the A, B, X and Y action buttons, and Start and Menu. In this first activity, **Button A** toggles the onboard LED on and off:

- Press Button → MCU senses the change → LED toggles ON/OFF

![3.1.1 - Buttons_Location](assets/3.1.1%20-%20Buttons_Location.png)

##### 📍 Button Pin Mapping

| Button           | Pico 2 / 2W Pin | Name in `board`        |
| ---------------- | ------------ | ---------------------- |
| **D-pad Up**     | `GP17`       | `board.BUTTON_UP`      |
| **D-pad Down**   | `GP18`       | `board.BUTTON_DOWN`    |
| **D-pad Left**   | `GP16`       | `board.BUTTON_LEFT`    |
| **D-pad Right**  | `GP19`       | `board.BUTTON_RIGHT`   |
| **A**            | `GP28`       | `board.BUTTON_A`       |
| **B**            | `GP27`       | `board.BUTTON_B`       |
| **X**            | `GP26`       | `board.BUTTON_X`       |
| **Y**            | `GP22`       | `board.BUTTON_Y`       |
| **Start**        | `GP21`       | `board.BUTTON_START`   |
| **Menu**         | `GP20`       | `board.BUTTON_MENU`    |

All buttons are **active-low**: each one connects its pin to GND when pressed. So they read `True` (HIGH) when idle and `False` (LOW) when pressed, and we enable the internal **pull-up** resistors.

🔧 Insert the following code:

```python
import time
import board
import digitalio

# Onboard LED
led = digitalio.DigitalInOut(board.LED)
led.direction = digitalio.Direction.OUTPUT
led.value = False

# Button A, active-low
btnA = digitalio.DigitalInOut(board.BUTTON_A)
btnA.direction = digitalio.Direction.INPUT
btnA.pull = digitalio.Pull.UP

# Track the last state for edge detection (pull-up idle = True)
last_A = True

print("Ready: Button A toggles the LED")

while True:
    current_A = btnA.value
    if last_A and not current_A:       # falling edge = fresh press
        led.value = not led.value
        print("Button A pressed -> LED toggled")
    last_A = current_A

    time.sleep(0.02)  # simple debounce / CPU relief
```

##### 🧪 Key Functions:

- `DigitalInOut(board.BUTTON_A)` - Access a GPIO pin.
- `pull = Pull.UP` - Enables the internal pull-up, making input **idle = HIGH**, **pressed = LOW**.
- **Edge detection** (`last_state` vs `current_state`) - Detects a *new* press rather than firing repeatedly while held.
- `led.value = not led.value` - Flips the LED each valid press.

#### 3.2: All Ten Buttons at Once - The `keypad` Module

Writing three lines of setup and an edge-detection check for **ten** buttons gets old fast. CircuitPython has a built-in module called **`keypad`** that watches a whole set of buttons for us **in the background**, debounces them, and hands us a neat queue of **events**: "button 4 was pressed", "button 4 was released".

🔧 Insert the following code:

```python
import board
import keypad

NAMES = ["UP", "DOWN", "LEFT", "RIGHT", "A", "B", "X", "Y", "START", "MENU"]
PINS = (
    board.BUTTON_UP, board.BUTTON_DOWN, board.BUTTON_LEFT, board.BUTTON_RIGHT,
    board.BUTTON_A, board.BUTTON_B, board.BUTTON_X, board.BUTTON_Y,
    board.BUTTON_START, board.BUTTON_MENU,
)

# value_when_pressed=False -> active-low, pull=True -> use the internal pull-ups
keys = keypad.Keys(PINS, value_when_pressed=False, pull=True)

print("Press any button...")

while True:
    event = keys.events.get()          # None if nothing happened
    if event:
        name = NAMES[event.key_number]  # key_number = position in PINS
        if event.pressed:
            print(name, "pressed")
        else:
            print(name, "released")
```

Press every button on PeeMo one by one, and check that each name appears on screen. This is also a great **hardware test** for a freshly assembled kit: a button that never shows up is a soldering joint worth checking!

##### 🧪 Key Concepts

- `keypad.Keys(pins, value_when_pressed, pull)` - Scans a list of buttons in the background.
- `keys.events.get()` - Returns the next **event** (or `None`), so you never miss a quick tap.
- `event.key_number` - Which button, as its position in the `PINS` tuple.
- `event.pressed` / `event.released` - What happened.

> 💡 Note:
> Events are perfect for "do something **once** per press" (jump, select a menu item). For "do something **while** held" (walk left while the D-pad is held), it is easier to read the button's current state every frame, as we will in §4.4 and with picogame in Chapter 6.



### Chapter 4:

#### 4.1: The LCD Screen

**Time to light up the screen!** PeeMo has a colour TFT LCD driven by an **ST7789** controller chip. The panel itself is 240×320 pixels; we mount it sideways, so in code it is a **landscape 320 × 240** screen, with **(0, 0)** in the **top-left corner**, `x` growing to the right and `y` growing **downwards**.

![4.1.1 - LCD_Location](assets/4.1.1%20-%20LCD_Location.png)

##### 🖥️ How the Screen is Driven

The Pico 2 / 2W talks to the ST7789 over **SPI**, a fast serial bus, sending it a stream of pixel colours. Every pixel is a **16-bit colour (RGB565)**: 5 bits of red, 6 of green and 5 of blue, about 65 thousand colours.

The good news: CircuitPython already sets all of this up for PeeMo before your code even starts. The screen is ready and waiting as **`board.DISPLAY`**.

##### 📍 LCD Pin Mapping

| LCD     | Pico 2 / 2W Pin |
| ------- | ------------ |
| SCK     | **GP2**      |
| MOSI    | **GP3**      |
| CS      | **GP1**      |
| DC      | **GP7**      |
| RESET   | **GP6**      |

> 💡 Note:
> You don't need these pins in your code, they are listed so you know which pins are **taken**. Never re-use them for something else.

##### 📦 Install the Text Library

Using **§2.4**, copy from the bundle into `CIRCUITPY/lib/`:

- `adafruit_display_text` (the whole folder)

#### 4.2: Hello World on the Screen (displayio)

CircuitPython's built-in graphics system is called **`displayio`**. You build a **Group** (think: a layer) of things to show, such as text labels, shapes and pictures, and hand it to the display. The display then redraws by itself whenever something changes.

🔧 Insert the following code:

```python
import board
import displayio
import terminalio
from adafruit_display_text import label

display = board.DISPLAY
group = displayio.Group()            # a container for everything we show

title = label.Label(terminalio.FONT, text="Hello, PeeMo!", color=0xFFAA00, scale=3)
title.anchor_point = (0.5, 0.5)      # position the label by its centre...
title.anchored_position = (display.width // 2, display.height // 2)   # ...in the middle
group.append(title)

hint = label.Label(terminalio.FONT, text="CircuitPython + Pico 2 W", color=0x66CCFF, scale=1)
hint.anchor_point = (0.5, 0.5)
hint.anchored_position = (display.width // 2, display.height // 2 + 40)
group.append(hint)

display.root_group = group           # show our group instead of PeeMo text

while True:
    pass                             # keep the program (and the picture) alive
```

##### 🧪 Key Concepts

- `board.DISPLAY` - The screen, already set up by CircuitPython.
- `displayio.Group()` - A container of things to draw.
- `label.Label(font, text, color, scale)` - A text label. `terminalio.FONT` is a font built into CircuitPython.
- `color=0xFFAA00` - Colours as `0xRRGGBB` hex, just like on web pages.
- `display.root_group = group` - Show this group on the screen.

> 💡 Note:
> When your program ends, CircuitPython puts its console text back on the screen. That's why we finish with `while True: pass`, to keep our picture showing.

#### 4.3: Drawing Shapes (vectorio)

Text is nice, but games need **shapes**. The built-in **`vectorio`** module draws rectangles, circles and polygons. Each shape needs a **Palette**, a little list of colours to paint with.

```python
import board
import displayio
import vectorio

display = board.DISPLAY
group = displayio.Group()

def palette(color):
    p = displayio.Palette(1)
    p[0] = color
    return p

# A dark blue background that covers the whole screen
group.append(vectorio.Rectangle(pixel_shader=palette(0x0A0C1E), width=320, height=240, x=0, y=0))

# Some shapes to look at
group.append(vectorio.Rectangle(pixel_shader=palette(0xFF8C00), width=60, height=40, x=30, y=30))
group.append(vectorio.Circle(pixel_shader=palette(0x00C8FF), radius=30, x=200, y=70))
group.append(vectorio.Polygon(pixel_shader=palette(0x50E070),
                              points=[(0, 0), (40, 80), (-40, 80)], x=160, y=130))

display.root_group = group

while True:
    pass
```

##### 🧪 Key Concepts

- `vectorio.Rectangle(pixel_shader, width, height, x, y)` - A filled box, `x, y` is its top-left corner.
- `vectorio.Circle(pixel_shader, radius, x, y)` - A filled circle, `x, y` is its **centre**.
- `vectorio.Polygon(pixel_shader, points, x, y)` - Any shape from a list of corner points.

#### 4.4: Moving a Shape with the D-pad

Now let's bring Chapters 3 and 4 together: the **D-pad moves a circle** around the screen. Because we want the circle to keep moving **while** a button is **held**, we read each button's current state every pass of the loop.

```python
import time
import board
import digitalio
import displayio
import vectorio

display = board.DISPLAY
group = displayio.Group()

def palette(color):
    p = displayio.Palette(1)
    p[0] = color
    return p

def button(pin):
    b = digitalio.DigitalInOut(pin)
    b.direction = digitalio.Direction.INPUT
    b.pull = digitalio.Pull.UP
    return b

up = button(board.BUTTON_UP)
down = button(board.BUTTON_DOWN)
left = button(board.BUTTON_LEFT)
right = button(board.BUTTON_RIGHT)

group.append(vectorio.Rectangle(pixel_shader=palette(0x0A0C1E), width=320, height=240, x=0, y=0))
RADIUS = 15
ball = vectorio.Circle(pixel_shader=palette(0xFFE028), radius=RADIUS, x=160, y=120)
group.append(ball)
display.root_group = group

SPEED = 4
while True:
    # buttons are active-low: "not up.value" means Up is being held
    if not left.value and ball.x > RADIUS:
        ball.x -= SPEED
    if not right.value and ball.x < display.width - RADIUS:
        ball.x += SPEED
    if not up.value and ball.y > RADIUS:
        ball.y -= SPEED
    if not down.value and ball.y < display.height - RADIUS:
        ball.y += SPEED
    time.sleep(0.02)
```

Try moving the ball around. It works... but look closely: the movement is a little **jerky**, and it would only get worse with more objects on screen. `displayio` is a general-purpose system, built for menus and dashboards rather than fast games. That is exactly the problem CircuitPython's built-in game engine, **picogame**, solves in Chapter 6.



### Chapter 5:

#### 5.1: Digital Sound - The I²S Speaker

**Everyone loves making noise!** Sound is produced when something **vibrates**, creating pressure waves in the air. PeeMo has a proper little speaker, driven by an **I²S amplifier chip**.

![5.1.1 - Speaker_Location](assets/5.1.1%20-%20Speaker_Location.png)

##### 🎶 How I²S Sound Works

A simple buzzer can only make **square-wave beeps**: a pin switching on and off. PeeMo is different. The Pico 2 / 2W sends real **digital audio**, a stream of numbers that describe the shape of the sound wave, thousands of times a second, over a 3-wire bus called **I²S** (Inter-IC Sound). The amplifier chip turns those numbers back into a smooth voltage and drives the speaker.

That means we can play **any** sound: smooth sine tones, synthesizer notes, even recorded `.wav` files.

- **BCLK** (bit clock) - ticks once for every bit of audio data
- **LR / WS** (word select) - says whether the current sample is for the left or right channel
- **DATA** - the audio numbers themselves

##### 📍 Speaker Pin Mapping

| I²S Amplifier | Pico 2 / 2W Pin | Name in `board`   |
| ------------- | ------------ | ----------------- |
| BCLK          | **GP14**     | `board.I2S_BCLK`  |
| LR (WS)       | **GP15**     | `board.I2S_WS`    |
| DATA (DIN)    | **GP13**     | `board.I2S_DIN`   |

#### 5.2: Your First Beep

Let's build one cycle of a **sine wave** as a list of numbers, then ask the I²S output to play it on a loop. Played 22,050 times a second, a 42-sample wave repeats 525 times a second, a **525 Hz** tone (very close to the musical note C5).

🔧 Insert the following code:

```python
import array
import math
import time
import board
import audiobusio
import audiocore

SAMPLE_RATE = 22050
LENGTH = 42                                   # samples in one wave cycle -> 22050 / 42 = 525 Hz

# One cycle of a sine wave, as 16-bit numbers (-15000 ... +15000 keeps the volume moderate)
wave = array.array("h", [int(math.sin(2 * math.pi * i / LENGTH) * 15000) for i in range(LENGTH)])

audio = audiobusio.I2SOut(board.I2S_BCLK, board.I2S_WS, board.I2S_DIN)
beep = audiocore.RawSample(wave, sample_rate=SAMPLE_RATE)

audio.play(beep, loop=True)    # start the tone
time.sleep(1)                  # let it play for 1 second
audio.stop()                   # silence

```

##### 🧪 Key Concepts

- `audiobusio.I2SOut(bclk, ws, din)` - Opens the I²S speaker output.
- `audiocore.RawSample(wave, sample_rate)` - Wraps our list of numbers as a playable sound.
- `audio.play(sound, loop=True)` / `audio.stop()` - Start and stop playback.

> 💡 Note:
> The `15000` sets the **volume** (the biggest a 16-bit number can be is `32767`). Our little amplifier & spaker will respond differently to different frequencies (volume is higher when freuqeuncy is higher), so start low and turn it up carefully.

#### 5.3: Playing a Melody with `synthio`

Building waves by hand is fun once, but for music CircuitPython has a built-in **synthesizer**, **`synthio`**. You "press" and "release" notes, just like keys on a keyboard, and `synthio` generates the sound for you.

Notes are identified by their **MIDI note number**: middle C is `60`, and every step up is one semitone (so `61` is C#, `72` is the C one octave higher). There's a full table in the **Appendix (§10.1)**.

🔧 Insert the following code, we will reproduce the welcome melody found across many of TomatoCube's creations:

```python
import time
import board
import audiobusio
import synthio

audio = audiobusio.I2SOut(board.I2S_BCLK, board.I2S_WS, board.I2S_DIN)
synth = synthio.Synthesizer(sample_rate=22050)
audio.play(synth)                              # the synthesizer now feeds the speaker

def play_note(midi, duration_ms):
    note = synthio.Note(synthio.midi_to_hz(midi), amplitude=0.4)
    synth.press(note)                          # key down: sound starts
    time.sleep(duration_ms / 1000)
    synth.release(note)                        # key up: sound stops
    time.sleep(0.01)                           # short rest between notes

# TomatoCube Welcome melody (E5, D5, F#4)
play_note(76, 120)   # E5
play_note(74, 120)   # D5
play_note(66, 160)   # F#4
```

##### 🧪 Key Concepts

- `synthio.Synthesizer(sample_rate)` - A software synthesizer that turns notes into sound.
- `audio.play(synth)` - Connects the synthesizer to the speaker (it keeps playing in the background).
- `synthio.Note(frequency, amplitude)` - One note. `amplitude` (0.0 to 1.0) is its volume.
- `synthio.midi_to_hz(76)` - Converts a MIDI note number to a frequency in Hz.
- `synth.press(note)` / `synth.release(note)` - Start and stop a note.

> 💡 Note:
> `synthio` can play **several notes at once**: press three notes before releasing any of them and you have a **chord**. Try `synth.press((n1, n2, n3))` with C, E and G (`60`, `64`, `67`).

#### 5.4: Button-Triggered Sound Effects

Let's combine Chapters 3 and 5: each action button plays its own note. We use the `keypad` events from §3.2, so each press plays exactly once.

```python
import board
import keypad
import audiobusio
import synthio

audio = audiobusio.I2SOut(board.I2S_BCLK, board.I2S_WS, board.I2S_DIN)
synth = synthio.Synthesizer(sample_rate=22050)
audio.play(synth)

PINS = (board.BUTTON_A, board.BUTTON_B, board.BUTTON_X, board.BUTTON_Y)
MIDI = (72, 74, 76, 79)          # C5, D5, E5, G5 - one note per button

keys = keypad.Keys(PINS, value_when_pressed=False, pull=True)
notes = [synthio.Note(synthio.midi_to_hz(m), amplitude=0.4) for m in MIDI]

print("Press A, B, X or Y to play a note")

while True:
    event = keys.events.get()
    if event:
        note = notes[event.key_number]
        if event.pressed:
            synth.press(note)      # sound while held...
        else:
            synth.release(note)    # ...stop when let go
```

You just built a tiny four-key **keyboard instrument**! Hold two buttons at once and you'll hear both notes together.



### Chapter 6:

#### 6.1: Meet picogame - CircuitPython's Built-In Game Engine

At the end of Chapter 4 we hit the limit of `displayio`: one moving ball was already a little jerky. Games need dozens of things moving smoothly at 30 frames per second or more.

**picogame** is the game engine that comes with **CircuitPython 11**. It has two parts:

- **The engine, `picogame`**, is built into CircuitPython itself, so it is always there, nothing to install. It is written in **C** for speed, and it draws the screen in thin horizontal **strips** while the Pico 2 / 2W's **DMA** hardware sends the previous strip to the LCD in the background, so drawing and sending happen at the same time.
- **The helper libraries** (`picogame_game`, `picogame_input`, `picogame_synth`...) are friendly Python libraries on top of the engine. Like other CircuitPython libraries they live in `CIRCUITPY/lib/`, and you already copied them there from the Starter Pack in §2.4.

The picogame way of building a game:

1. **Set up** a **Scene** (the game world).
2. **Add** your objects (**Sprites**) to the scene **once**.
3. Run a **game loop**: read the buttons, **move** your sprites, **refresh** the scene, wait for the next frame. Repeat forever.

You never "erase and redraw" yourself: change a sprite's `x` and `y`, and `scene.refresh()` redraws only what changed.

##### ⚙️ The `settings.toml` File

picogame works on many different handhelds, so it needs to be told **which pin is which button** and **what kind of speaker** it has. That is what the Starter Pack's `settings.toml` (in the root of `CIRCUITPY`) is for:

```toml
# Buttons: active-low, wired to GND. Token = LOGICAL=GPpin. Menu maps to SELECT.
PICOGAME_BUTTONS = "UP=GP17 DOWN=GP18 LEFT=GP16 RIGHT=GP19 A=GP28 B=GP27 X=GP26 Y=GP22 START=GP21 SELECT=GP20"
PICOGAME_PULL = "up"

# Audio: 3-wire I2S amp on I2S_BCLK/I2S_WS/I2S_DIN (needs the patched lib/picogame_audioout.py)
PICOGAME_I2S_DAC = "ns4168"
```

> 💡 Note:
> picogame calls the **Menu** button **`SELECT`**, the name used on most game controllers. So in picogame code, Menu is `btn.SELECT`.

#### 6.2: One Thing on Screen

🔧 Insert the following code:

```python
import picogame as pg
import picogame_game
import picogame_clock
import picogame_shapes as shp

# Take over the screen and get a Scene to put things in
scene, _, _ = picogame_game.setup(background=pg.rgb565(10, 12, 30))
W, H = picogame_game.screen()          # 320 x 240 on PeeMo

# A 24x24 orange square, placed in the middle of the screen
player = pg.Sprite(shp.rect(24, 24, pg.rgb565(255, 140, 0)), W // 2 - 12, H // 2 - 12)
scene.add(player)                       # add it ONCE

clock = picogame_clock.Clock(30)        # 30 frames per second

while True:
    scene.refresh()                     # draw everything that changed
    clock.tick()                        # wait for the next frame
```

An orange square sits in the middle of a dark blue screen. Not exciting yet, but every picogame game starts exactly like this.

![6.2.1 - picogame_step1](assets/6.2.1%20-%20picogame_step1.png)

##### 🧪 Key Concepts

- `picogame_game.setup(background)` - Takes over the screen and returns a **Scene**.
- `picogame_game.screen()` - The screen size `(width, height)`. Use it instead of typing `320` and `240`, so your game also fits other screens.
- `pg.rgb565(r, g, b)` - Makes a colour from red, green and blue (each 0-255).
- `shp.rect(w, h, color)` - Makes a solid rectangle **bitmap** (a small picture).
- `pg.Sprite(bitmap, x, y)` - A thing on screen: a bitmap at a position.
- `scene.add(sprite)` - Puts the sprite into the scene, once.
- `picogame_clock.Clock(30)` / `clock.tick()` - Keeps the loop at a steady 30 frames per second.

#### 6.3: Moving with the D-pad

Now we read the buttons inside the game loop. `picogame_input.Buttons()` reads the button map from `settings.toml`, so the same game code works on any picogame handheld.

```python
import picogame as pg
import picogame_game
import picogame_clock
import picogame_input
import picogame_shapes as shp

scene, _, _ = picogame_game.setup(background=pg.rgb565(10, 12, 30))
W, H = picogame_game.screen()

SIZE = 24
player = pg.Sprite(shp.rect(SIZE, SIZE, pg.rgb565(255, 140, 0)), W // 2 - SIZE // 2, H // 2 - SIZE // 2)
scene.add(player)

btn = picogame_input.Buttons()          # reads the button map from settings.toml
clock = picogame_clock.Clock(30)
SPEED = 4

while True:
    btn.poll()                          # read all buttons once per frame

    # True counts as 1 and False as 0, so this gives -1, 0 or +1
    dx = btn.is_pressed(btn.RIGHT) - btn.is_pressed(btn.LEFT)
    dy = btn.is_pressed(btn.DOWN) - btn.is_pressed(btn.UP)

    # move, then keep the square fully on screen
    player.x = max(0, min(W - SIZE, player.x + dx * SPEED))
    player.y = max(0, min(H - SIZE, player.y + dy * SPEED))

    scene.refresh()
    clock.tick()
```

Compare this with §4.4: the square glides smoothly, and diagonals work by holding two directions.

##### 🧪 Key Concepts

- `btn.poll()` - Reads every button once at the start of the frame.
- `btn.is_pressed(btn.LEFT)` - `True` while the button is **held**.
- `btn.just_pressed(btn.A)` - `True` only on the **one frame** the button goes down (we'll use it in §6.5).
- `max(0, min(W - SIZE, ...))` - "Clamps" the position so the square can't leave the screen.

#### 6.4: A Star to Collect & a Score

A game needs a goal! Let's add a **star** to collect and a **score** shown in the corner. picogame can tell us when two sprites touch with `sprite.overlaps()`.

```python
import terminalio
import picogame as pg
import picogame_game
import picogame_clock
import picogame_input
import picogame_shapes as shp
import picogame_ui as ui

BG = pg.rgb565(10, 12, 30)
scene, _, _ = picogame_game.setup(background=BG)
W, H = picogame_game.screen()

SIZE = 24
player = pg.Sprite(shp.rect(SIZE, SIZE, pg.rgb565(255, 140, 0)), W // 2 - SIZE // 2, H // 2 - SIZE // 2)
scene.add(player)

# A star to collect: a yellow circle
STAR = 12
star = pg.Sprite(shp.circle(STAR, pg.rgb565(255, 230, 40)), 40, 40)
scene.add(star)

# Text in the top-left corner, on the background colour
hud = ui.SceneLabel(scene, pg, terminalio.FONT, 4, 2, pg.rgb565(255, 255, 255), BG)
score = 0
hud.set("SCORE 0")

btn = picogame_input.Buttons()
clock = picogame_clock.Clock(30)
SPEED = 4

# positions the star jumps between
SPOTS = [(40, 40), (260, 50), (150, 190), (60, 180), (270, 170), (160, 60)]
spot = 0

while True:
    btn.poll()
    dx = btn.is_pressed(btn.RIGHT) - btn.is_pressed(btn.LEFT)
    dy = btn.is_pressed(btn.DOWN) - btn.is_pressed(btn.UP)
    player.x = max(0, min(W - SIZE, player.x + dx * SPEED))
    player.y = max(14, min(H - SIZE, player.y + dy * SPEED))

    if player.overlaps(star):           # touching the star?
        score += 1
        hud.set("SCORE %d" % score)     # only update text when it changes
        spot = (spot + 1) % len(SPOTS)
        star.x, star.y = SPOTS[spot]

    scene.refresh()
    clock.tick()
```

![6.4.1 - picogame_star](assets/6.4.1%20-%20picogame_star.png)

##### 🧪 Key Concepts

- `shp.circle(diameter, color)` - A round bitmap.
- `ui.SceneLabel(scene, pg, font, x, y, fg, bg)` - A line of text that lives in the scene.
- `hud.set("...")` - Changes the text. Only call it when the text actually changes, it is slower than moving a sprite.
- `player.overlaps(star)` - `True` when the two sprites' boxes touch.
- The `player.y` limit is now `14`, so the square can't cover the score.

#### 6.5: Adding Sound - Hello World with Audio

Last step: sound effects! **`picogame_synth`** is picogame's sound helper. It uses the same `synthio` synthesizer you met in §5.3, but it is built for games: sounds play **in the background**, so the game never pauses while a note is playing.

```python
import terminalio
import picogame as pg
import picogame_game
import picogame_clock
import picogame_input
import picogame_shapes as shp
import picogame_ui as ui
import picogame_synth as snd

BG = pg.rgb565(10, 12, 30)
scene, _, _ = picogame_game.setup(background=BG)
W, H = picogame_game.screen()

SIZE = 24
player = pg.Sprite(shp.rect(SIZE, SIZE, pg.rgb565(255, 140, 0)), W // 2 - SIZE // 2, H // 2 - SIZE // 2)
scene.add(player)
STAR = 12
star = pg.Sprite(shp.circle(STAR, pg.rgb565(255, 230, 40)), 40, 40)
scene.add(star)

hud = ui.SceneLabel(scene, pg, terminalio.FONT, 4, 2, pg.rgb565(255, 255, 255), BG)
score = 0
hud.set("SCORE 0")

# ---- NEW: sound ----
synth = snd.Synth()                                     # opens the I2S speaker
DING = snd.note(84, snd.SQUARE, decay=0.15)             # C6, a short bright "ding"
JUMP = snd.note(60, snd.TRIANGLE, decay=0.10)           # C4
WELCOME = [(0, snd.note(76, snd.SQUARE, decay=0.12)),   # E5
           (4, snd.note(74, snd.SQUARE, decay=0.12)),   # D5
           (8, snd.note(66, snd.SQUARE, decay=0.20))]   # F#4
synth.sfx_seq(WELCOME)                                  # TomatoCube welcome jingle

btn = picogame_input.Buttons()
clock = picogame_clock.Clock(30)
SPEED = 4
SPOTS = [(40, 40), (260, 50), (150, 190), (60, 180), (270, 170), (160, 60)]
spot = 0

while True:
    btn.poll()
    dx = btn.is_pressed(btn.RIGHT) - btn.is_pressed(btn.LEFT)
    dy = btn.is_pressed(btn.DOWN) - btn.is_pressed(btn.UP)
    player.x = max(0, min(W - SIZE, player.x + dx * SPEED))
    player.y = max(14, min(H - SIZE, player.y + dy * SPEED))

    if btn.just_pressed(btn.A):                         # NEW: a button sound
        synth.sfx(JUMP)

    if player.overlaps(star):
        score += 1
        hud.set("SCORE %d" % score)
        synth.sfx(DING)                                 # NEW: ding on collect
        spot = (spot + 1) % len(SPOTS)
        star.x, star.y = SPOTS[spot]

    synth.tick()                                        # NEW: keeps jingles in time
    scene.refresh()
    clock.tick()
```

PeeMo now plays the TomatoCube welcome jingle at start-up, **dings** every time you collect the star, and Button A makes a sound. Congratulations, that is a complete (tiny) game! 🎉

##### 🧪 Key Concepts

- `snd.Synth()` - Opens the speaker for picogame. If something goes wrong with the audio, the game still runs, just silently.
- `snd.note(midi, waveform, decay=...)` - Builds a sound **once**, at start-up. Waveforms: `snd.SQUARE`, `snd.TRIANGLE`, `snd.SINE`, `snd.SAW`, `snd.NOISE`.
- `synth.sfx(note)` - Plays a one-off sound effect in the background.
- `synth.sfx_seq([(frames, note), ...])` - Plays a timed sequence. The numbers are **frames** after the start (at 30 frames per second, `4` frames is about 0.13 s).
- `synth.tick()` - Must be called once per frame so sequences stay in time.

> 💡 Note:
> No sound? Add `PICOGAME_DEBUG = 1` to `settings.toml`, run the game again, and read the `[picogame] audioout: ...` message in Thonny's console, it says what went wrong. Remove the line again once sound works.

#### 6.6: Where to Go Next with picogame

You have only scratched the surface. picogame also does **tilemaps** (whole levels made of tiles), **animated sprites**, **particles** (explosions, sparkles), **cameras** that follow the player through a world bigger than the screen, and **saved games**.

The picogame project has three excellent step-by-step game tutorials, each one ending with a finished game:

| Tutorial        | Genre                    | What you'll learn                                        |
| --------------- | ------------------------ | -------------------------------------------------------- |
| **01-bounce**   | Breakout / Arkanoid      | ball physics, bouncing, a brick wall, a HUD, particles, sound |
| **02-starship** | top-down space shooter   | rotation, thrust, bullets and enemies, waves, a title screen |
| **03-quest**    | top-down RPG             | a scrolling world, walls, walking animation, an NPC and a quest |

Find them at https://github.com/MakerClassCZ/picogame/tree/main/tutorials. Every step runs on PeeMo as-is: copy the step file to `CIRCUITPY` as `code.py`, plus any `lib/` helpers it lists in its header comment.

> 💡 Note:
> You can even try games **in your web browser** first, no PeeMo needed, on the picogame website: https://picogame.makerclass.cz

##### 🎁 Bonus: A Whole Menu of Ready-Made Games

The picogame project also offers free **games packs** made for CircuitPython 11: a ready-made `CIRCUITPY` layout with a **game launcher** (a menu where you pick a game with the D-pad) plus many finished games and demos. PeeMo uses the **RP2350** pack: https://picogame.makerclass.cz/download/picogame-rp2350.zip

1. **Back up** your own files from `CIRCUITPY` first (the pack replaces `code.py`).
2. Extract the pack onto the `CIRCUITPY` drive.
3. Copy the **Starter Pack's** `settings.toml` and `lib/` onto `CIRCUITPY` again, **after** the pack, so PeeMo keeps its button map and sound settings.
4. Eject the drive and press PeeMo's **RESET** button: the launcher appears. **UP/DOWN** to choose, **A** to play.



### Chapter 7:

#### 7.1: I²C & the Grove Socket

##### 7.1.1: 🐙 I²C Expansion Bus

**I²C** (Inter-Integrated Circuit) is a two-wire serial communication protocol invented by **Philips Semiconductor** (now NXP) in the early 1980s. It is widely used to connect low-speed peripherals like sensors, displays, and clocks to microcontrollers. Its superpower is that **many devices share the same two wires**, each one answering to a unique **address**.

PeeMo brings the I²C bus out through its **Grove** socket on:

- **SDA (Serial Data Line)** → `GP4`
- **SCL (Serial Clock Line)** → `GP5`

![7.1.1 - Grove_Location](assets/7.1.1%20-%20Grove_Location.png)

##### 📍 I²C Pin Mapping

| I²C | Pico 2 / 2W Pin | Name in `board` |
| --- | ------------ | --------------- |
| SDA | **GP4**      | `board.SDA`     |
| SCL | **GP5**      | `board.SCL`     |

> 💡 Note:
> CircuitPython sets up PeeMo's Grove bus for you: just call **`board.I2C()`**. No need to remember which pin is clock and which is data.

#### 7.2: Finding Devices on the Bus

Plug any Grove (or, with an adapter cable, Qwiic / STEMMA QT) I²C device into the socket, then scan the bus to see its address:

```python
import board

i2c = board.I2C()          # the Grove bus (SCL = GP5, SDA = GP4)

while not i2c.try_lock():
    pass
print("I2C devices found:", [hex(addr) for addr in i2c.scan()])
i2c.unlock()
```

##### 🧪 Key Concepts

- `board.I2C()` - The ready-made Grove I²C bus.
- `i2c.try_lock()` / `i2c.unlock()` - Only one piece of code may use the bus at a time, so we "lock" it while scanning.
- `i2c.scan()` - Lists the addresses of every device on the bus.

> 💡 Note:
> Have an **I²C Ketchup Pack** too? Like **Ketchup Pack #03 - I²C 1602 LCD + RTC Module** or **Ketchup Pack #04 - I²C Environment Sensor **, both are Grove I²C devices, and they work on PeeMo as well! Take the code from the Bear-Buddy mini-camp and replace `busio.I2C(board.IO6, board.IO5)` with `board.I2C()`.

#### 7.3: 🎮 Meet a Real Game Controller - The Wii Nunchuk

So far most gadget available to Makers & Hobbiest on the I²C bus has been a "Maker" part. Now let's talk to a piece of **real, off-the-shelf gaming hardware**: the **Nunchuk**, the left-hand controller that plugged into the Nintendo **Wii Remote** back in 2006. Millions were made, so they are cheap and easy to find, both original and third-party.

![7.3.1 - Wii_Nunchuk](assets/7.3.1%20-%20Wii_Nunchuk.png)

Here's the secret: inside its cable, the Nunchuk talks to the Wii Remote over **I²C**, the very same bus as our Grove socket. All we need is the right socket for its plug. Packed inside that small controller are:

| Part              | What it measures                                        | Values we get              |
| ----------------- | ------------------------------------------------------- | -------------------------- |
| **Thumbstick**    | Two analog axes, left-right (x) and up-down (y)         | `0` to `255`, about `128` in the middle |
| **C button**      | The small round button on top                           | `True` while pressed       |
| **Z button**      | The big trigger on the front                            | `True` while pressed       |
| **Accelerometer** | Three axes (x, y, z): **tilt**, **movement** and **gravity** | `0` to `1023`, about `512` means "no force on this axis" |

Yes, the Nunchuk really has a **3-axis accelerometer** in it! That's how Wii games knew when you were swinging, punching or tilting. Gravity is a force too, so when the Nunchuk sits still, the accelerometer tells us **which way is down**, and from that, how it is **tilted**.

##### 🍅 Ketchup Pack #09 - I²C 0.91" OLED + Wii Nunchuck

To connect the Nunchuk to PeeMo we use TomatoCube's **Ketchup Pack #09**, a small I²C module with everything on one board:

- a genuine **Nunchuk socket**, so the controller's plug clicks in securely,
- a **0.91-inch OLED display**, 128 × 32 pixels, a handy second screen,
- **2 Grove connectors** and **1 Qwiic connector**, so you can chain more I²C gadgets after it,
- and a **Grove to Grove cable** in the box.

![7.3.2 - Ketchup_Pack_09](assets/7.3.2%20-%20Ketchup_Pack_09.png)

##### 🔌 Connecting It

1. Connect PeeMo's **Grove socket** to either **Grove connector** on the Ketchup Pack with the Grove to Grove cable.
2. Push the Nunchuk's plug into the Ketchup Pack's **Nunchuk socket**. It only fits **one way round**, so don't force it: if it doesn't slide in, flip it over.
3. The spare connectors carry the same I²C bus. You can plug more Grove or Qwiic devices in there, and they all work together.

![7.3.3 - Ketchup_Pack_09_Connection](assets/7.3.3%20-%20Ketchup_Pack_09_Connection.png)

##### 📦 Install the Libraries

Using **§2.4**, copy from the bundle into `CIRCUITPY/lib/`:

- `adafruit_nunchuk.mpy` - the Nunchuk
- `adafruit_ssd1306.mpy` - the OLED display
- `adafruit_framebuf.mpy` - drawing text and shapes for the OLED
- `adafruit_bus_device` (the whole folder)

And one more file, into the **root** of `CIRCUITPY` (not into `lib`):

- `font5x8.bin` - the little font the OLED uses for text. It's in the **PeeMo Starter Pack**, and it originally comes from the examples of Adafruit's framebuf library.

##### 📍 The Ketchup Pack on the I²C Bus

| Device             | I²C Address |
| ------------------ | ----------- |
| 0.91" OLED display | `0x3C`      |
| Wii Nunchuk        | `0x52` (fixed, it cannot be changed) |

Run the scanner from §7.2 with the Ketchup Pack and the Nunchuk plugged in: you should see **both** `0x3c` and `0x52` in the list. Two devices, two addresses, one pair of wires!

##### 👋 Hello, OLED!

Before the Nunchuk, a quick test of the little screen. 🔧 Insert the following code:

```python
import board
import busio
import adafruit_ssd1306

i2c = busio.I2C(board.SCL, board.SDA, frequency=400_000)   # the Grove bus, at fast speed
oled = adafruit_ssd1306.SSD1306_I2C(128, 32, i2c)          # 128 x 32 pixels, address 0x3C

oled.fill(0)                                  # clear the screen (0 = off / black)
oled.text("Hello, PeeMo!", 0, 0, 1)           # text, x, y, colour (1 = on / white)
oled.text("Ketchup Pack #09", 0, 12, 1)
oled.rect(0, 24, 128, 8, 1)                   # an outline box...
oled.fill_rect(2, 26, 80, 4, 1)               # ...with a bar inside
oled.show()                                   # send the picture to the screen
```

![7.3.4 - OLED_Hello](assets/7.3.4%20-%20OLED_Hello.png)

##### 🧪 Key Concepts

- `busio.I2C(board.SCL, board.SDA, frequency=400_000)` - The Grove bus at **fast** speed. `board.I2C()` runs at 100 kHz, which is fine for sensors. But a whole OLED picture is 512 bytes, so 400 kHz sends it **4 times faster**, in about a hundredth of a second. The Nunchuk is happy at that speed too.
- `adafruit_ssd1306.SSD1306_I2C(128, 32, i2c)` - The OLED: 128 pixels wide, 32 pixels tall.
- `oled.fill(0)` - Clear everything (`0` = pixel off, `1` = pixel on).
- `oled.text("...", x, y, 1)` - Write text. Each letter is 6 pixels wide and 8 tall, so the screen fits **4 lines of 21 letters**. Add `size=2` or `size=3` for bigger letters.
- `oled.rect(x, y, w, h, 1)` / `oled.fill_rect(...)` - An outline box / a filled box.
- `oled.show()` - **Nothing appears until you call this!** You draw the whole picture in PeeMo's memory first, then send it to the screen in one go.

#### 7.4: Reading the Stick, Buttons & Accelerometer

Now the Nunchuk itself. This program shows everything it measures, in Thonny's console **and** on the OLED, including a little **stick map**: a box with a dot that follows the thumbstick.

🔧 Insert the following code:

```python
import time
import board
import busio
import adafruit_nunchuk
import adafruit_ssd1306

i2c = busio.I2C(board.SCL, board.SDA, frequency=400_000)
nunchuk = adafruit_nunchuk.Nunchuk(i2c)                    # the Nunchuk (address 0x52)
oled = adafruit_ssd1306.SSD1306_I2C(128, 32, i2c)          # the OLED (address 0x3C)

BOX_X = 98                                    # where the stick map is drawn on the OLED

while True:
    v = nunchuk.values                        # read EVERYTHING in one go
    stick = v.joystick
    acc = v.acceleration
    
    # Print to console and PeeMo's Screen, Uncomment botto 2 lines if needed.
    # print("stick x={:3d} y={:3d} | C={:d} Z={:d} | tilt x={:4d} y={:4d} z={:4d}".format(
    #    stick.x, stick.y, v.buttons.C, v.buttons.Z, acc.x, acc.y, acc.z))

    oled.fill(0)
    oled.text("X{:3d}  Y{:3d}".format(stick.x, stick.y), 0, 0, 1)
    oled.text("C {:d}   Z {:d}".format(v.buttons.C, v.buttons.Z), 0, 12, 1)
    oled.text("A{:4d}{:4d}{:4d}".format(acc.x, acc.y, acc.z), 0, 24, 1)
    # a live "stick map": a box with a dot that follows the stick
    oled.rect(BOX_X, 0, 30, 32, 1)
    dot_x = BOX_X + 2 + stick.x * 24 // 255
    dot_y = 2 + (255 - stick.y) * 26 // 255   # stick up = dot up
    oled.fill_rect(dot_x, dot_y, 3, 3, 1)
    oled.show()
    time.sleep(0.01)
```

![7.4.1 - OLED_Nunchuk_Readout](assets/7.4.1%20-%20OLED_Nunchuk_Readout.png)

Now play with it while you watch the numbers change:

1. **Push the stick** in every direction. Which way makes `x` go up? And `y`? Watch the dot follow your thumb!
2. **Press C and Z**: they switch from `0` to `1`.
3. **Lay the Nunchuk flat** on the table and keep it still. Note down the three `A` numbers.
4. **Tilt it** left, right, forwards and backwards. Which number changes for each tilt, and in which direction?
5. **Stand it on its end**, then **turn it upside down**. Watch how gravity moves from one axis to another.

##### 🧪 Key Concepts

- **One bus, two devices** - The Nunchuk and the OLED share the same `i2c` bus. Each one answers only to its own address.
- `adafruit_nunchuk.Nunchuk(i2c)` - Connects to the Nunchuk.
- `nunchuk.values` - Reads the stick, the buttons and the accelerometer in **one** I²C conversation (faster than asking three times).
- `v.joystick.x` / `v.joystick.y` - Stick position, about `128` when centred.
- `v.buttons.C` / `v.buttons.Z` - `True` while pressed.
- `v.acceleration.x` / `.y` / `.z` - Force on each axis. At rest, the axis pointing straight up or down feels **gravity** (1 g), roughly **200 counts** away from `512`.
- `"X{:3d}".format(value)` - Puts a number into text, always 3 characters wide, so the numbers on the OLED don't jump around.
- **The stick map** - We turn the stick's `0`-`255` range into a position inside the box. The screen's `y` grows **downwards**, so `255 - stick.y` makes "stick up" move the dot up.

> 💡 Note:
> Every Nunchuk is a little different. The stick might rest at `126` instead of `128`, and third-party Nunchuks often don't reach all the way to `0` and `255`. That is why our game code in §7.6 measures from the centre and ignores small movements.

#### 7.5: Shake to Roll a Dice

The accelerometer doesn't only feel tilt, it feels **movement**. When you shake the Nunchuk, its readings jump around wildly. If we add up how much all three axes changed since the last reading, a big number means **"Shake!"**. And the OLED makes a perfect little dice display.

```python
import time
import random
import board
import busio
import adafruit_nunchuk
import adafruit_ssd1306

i2c = busio.I2C(board.SCL, board.SDA, frequency=400_000)
nunchuk = adafruit_nunchuk.Nunchuk(i2c)
oled = adafruit_ssd1306.SSD1306_I2C(128, 32, i2c)
SHAKE = 300                               # how big a change counts as a shake


def show_dice(number):
    oled.fill(0)
    oled.text("YOU", 4, 4, 1)
    oled.text("ROLLED", 4, 18, 1)
    oled.rect(78, 2, 30, 28, 1)               # the dice outline
    oled.text(str(number), 86, 5, 1, size=3)  # size=3 makes the digit 3x bigger
    oled.show()


oled.fill(0)
oled.text("SHAKE ME", 16, 8, 1, size=2)
oled.show()
print("Shake the Nunchuk to roll a dice!")

last = nunchuk.acceleration
while True:
    a = nunchuk.acceleration
    change = abs(a.x - last.x) + abs(a.y - last.y) + abs(a.z - last.z)
    last = a

    if change > SHAKE:
        for _ in range(6):                    # a quick "rolling" animation
            show_dice(random.randint(1, 6))
            time.sleep(0.06)
        number = random.randint(1, 6)
        show_dice(number)
        print("Shake! You rolled a", number)
        time.sleep(0.5)                       # wait, so one shake doesn't roll twice
        last = nunchuk.acceleration

    time.sleep(0.05)
```

![7.5.1 - OLED_Dice](assets/7.5.1%20-%20OLED_Dice.png)

Too easy to trigger, or too hard? Change `SHAKE`. A smaller number means a gentle shake is enough.

##### 🧪 Key Concepts

- `def show_dice(number):` - A **function** we wrote ourselves, because we draw the dice in two places (the rolling animation and the final number).
- `oled.text(str(number), 86, 5, 1, size=3)` - `str()` turns the number into text, and `size=3` draws it three times bigger.
- **The rolling animation** - Six quick random numbers before the real one, just for fun. Real dice wobble too!

> 💡 Note:
> Add sound with Chapter 5: play a short "rattle" with `synthio` while the dice rolls, or show the number big on PeeMo's LCD as well.

#### 7.6: The Nunchuk as a picogame Controller

Time to play the game from §6.5 with a **real game controller**! picogame lets you **attach** extra controllers to `picogame_input.Buttons()`. An attached controller is just an object with a `read()` method that tells picogame which buttons are held, so the game itself doesn't need to know a Nunchuk exists. And while the LCD shows the game, the OLED becomes a second **scoreboard**.

Save this as **`nunchuk_pad.py`** in `CIRCUITPY/lib/`. It turns the stick into the D-pad, **C** into **A** and **Z** into **B**. Set `tilt=True` and you steer by **tilting** the Nunchuk instead!

```python
# nunchuk_pad.py - use a Wii Nunchuk as a picogame controller.
# Copy this file to CIRCUITPY/lib/
import picogame_input as pi


class NunchukPad:
    """Turns a Nunchuk into picogame buttons: stick (or tilt) -> D-pad, C -> A, Z -> B."""

    def __init__(self, nunchuk, tilt=False, invert_x=False, invert_y=False):
        self.nunchuk = nunchuk
        self.tilt = tilt
        self.invert_x = invert_x
        self.invert_y = invert_y
        self.state = 0
        if tilt:
            # Tilt is measured from how you hold the Nunchuk right now,
            # so hold it level while the game starts.
            self.on, self.off = 70, 45       # tilt needed to start / stop moving
            total_x = total_y = 0
            for _ in range(8):
                a = nunchuk.acceleration
                total_x += a.x
                total_y += a.y
            self.centre_x = total_x // 8
            self.centre_y = total_y // 8
        else:
            self.on, self.off = 45, 30       # stick push needed to start / stop moving
            self.centre_x = self.centre_y = 128

    def _axis(self, value, low_bit, high_bit):
        """One axis -> at most one direction. Two thresholds stop flickering near the edge."""
        if self.state & (low_bit | high_bit):
            limit = self.off                 # already moving: keep going until well back
        else:
            limit = self.on                  # not moving yet: needs a clear push
        if value < -limit:
            return low_bit
        if value > limit:
            return high_bit
        return 0

    def read(self):
        """Called by picogame every frame: returns the pressed buttons as bits."""
        v = self.nunchuk.values              # ONE I2C read: stick, buttons and tilt
        if self.tilt:
            x, y = v.acceleration.x, v.acceleration.y
        else:
            x, y = v.joystick.x, v.joystick.y
        dx = x - self.centre_x
        dy = y - self.centre_y
        if self.invert_x:
            dx = -dx
        if self.invert_y:
            dy = -dy

        mask = self._axis(dx, pi.LEFT, pi.RIGHT) | self._axis(dy, pi.DOWN, pi.UP)
        if v.buttons.C:
            mask |= pi.A
        if v.buttons.Z:
            mask |= pi.B
        self.state = mask
        return mask
```

Now the game from §6.5. Only the lines marked **NEW** have changed:

```python
import terminalio
import picogame as pg
import picogame_game
import picogame_clock
import picogame_input
import picogame_shapes as shp
import picogame_ui as ui
import picogame_synth as snd
import board                                            # NEW
import busio                                            # NEW
import adafruit_nunchuk                                 # NEW
import adafruit_ssd1306                                 # NEW
from nunchuk_pad import NunchukPad                      # NEW

BG = pg.rgb565(10, 12, 30)
scene, _, _ = picogame_game.setup(background=BG)
W, H = picogame_game.screen()

SIZE = 24
player = pg.Sprite(shp.rect(SIZE, SIZE, pg.rgb565(255, 140, 0)), W // 2 - SIZE // 2, H // 2 - SIZE // 2)
scene.add(player)
STAR = 12
star = pg.Sprite(shp.circle(STAR, pg.rgb565(255, 230, 40)), 40, 40)
scene.add(star)

hud = ui.SceneLabel(scene, pg, terminalio.FONT, 4, 2, pg.rgb565(255, 255, 255), BG)
score = 0
hud.set("SCORE 0")

synth = snd.Synth()                                     # opens the I2S speaker
DING = snd.note(84, snd.SQUARE, decay=0.15)             # C6, a short bright "ding"
JUMP = snd.note(60, snd.TRIANGLE, decay=0.10)           # C4
WELCOME = [(0, snd.note(76, snd.SQUARE, decay=0.12)),   # E5
           (4, snd.note(74, snd.SQUARE, decay=0.12)),   # D5
           (8, snd.note(66, snd.SQUARE, decay=0.20))]   # F#4
synth.sfx_seq(WELCOME)                                  # TomatoCube welcome jingle

btn = picogame_input.Buttons()

# ---- NEW: the Ketchup Pack #09 - a Nunchuk controller and an OLED scoreboard ----
TILT = False                      # True = steer by tilting the Nunchuk instead of the stick
nunchuk = oled = None
try:
    i2c = busio.I2C(board.SCL, board.SDA, frequency=400_000)   # one fast bus for both
except (RuntimeError, ValueError):
    i2c = None                    # nothing plugged into the Grove socket
if i2c:
    try:
        nunchuk = adafruit_nunchuk.Nunchuk(i2c)
        btn.attach(NunchukPad(nunchuk, tilt=TILT))
    except (OSError, ValueError, RuntimeError):
        pass
    try:
        oled = adafruit_ssd1306.SSD1306_I2C(128, 32, i2c)
    except (OSError, ValueError, RuntimeError):
        pass
print("Nunchuk:", "connected" if nunchuk else "not found - PeeMo buttons still work")


def show_score():
    """Draw the score on the OLED (only call it when the score changes)."""
    if oled is None:
        return
    oled.fill(0)
    oled.text("SCORE", 0, 0, 1)
    oled.text(str(score), 0, 12, 1, size=2)
    oled.text("TILT" if TILT else "STICK", 98, 0, 1)
    if nunchuk is None:
        oled.text("NO NUNCHUK", 68, 24, 1)
    oled.show()


show_score()

clock = picogame_clock.Clock(30)
SPEED = 4
SPOTS = [(40, 40), (260, 50), (150, 190), (60, 180), (270, 170), (160, 60)]
spot = 0

while True:
    btn.poll()
    dx = btn.is_pressed(btn.RIGHT) - btn.is_pressed(btn.LEFT)
    dy = btn.is_pressed(btn.DOWN) - btn.is_pressed(btn.UP)
    player.x = max(0, min(W - SIZE, player.x + dx * SPEED))
    player.y = max(14, min(H - SIZE, player.y + dy * SPEED))

    if btn.just_pressed(btn.A):                         # A, or C on the Nunchuk
        synth.sfx(JUMP)

    if player.overlaps(star):
        score += 1
        hud.set("SCORE %d" % score)
        show_score()                                    # NEW: update the OLED too
        synth.sfx(DING)
        spot = (spot + 1) % len(SPOTS)
        star.x, star.y = SPOTS[spot]

    synth.tick()
    scene.refresh()
    clock.tick()
```

![7.6.1 - OLED_Scoreboard](assets/7.6.1%20-%20OLED_Scoreboard.png)

Play with the stick, then change `TILT = False` to `TILT = True`, restart, and steer by tilting. Hold the Nunchuk level while the game starts, that position becomes "centre".

##### 🧪 Key Concepts

- `btn.attach(source)` - Adds another controller. PeeMo's own buttons still work, so two people can even share the controls.
- `read()` - picogame calls it every frame. It returns the held buttons as **bits**, joined together with `|` (for example `pi.LEFT | pi.A`).
- **Two thresholds (`on` and `off`)** - Moving starts at a clear push, and only stops once the stick is well back. With one threshold, a thumb resting near the edge makes the square stutter.
- `show_score()` - Redraws the OLED **only when the score changes**. Sending a picture to the OLED takes a moment, so doing it every frame would slow the game down.
- `try` / `except` - If the Ketchup Pack or the Nunchuk isn't plugged in, the game still runs with PeeMo's buttons. Without a Nunchuk, the OLED says **NO NUNCHUK**.

> 💡 Note:
> Tilting moves the square the **wrong way**? Every Nunchuk is mounted the same inside, but which way *you* call "forward" is up to you! Flip a direction with `NunchukPad(nunchuk, tilt=True, invert_y=True)` (or `invert_x=True`).

#### 7.7: What Students Can Try Next

- **Show a sensor on screen:** read a Grove temperature sensor and display the value on the OLED, or on PeeMo's LCD with a `label` from §4.2.
- **A clock game:** put the DS1307's time in the corner of your picogame game from §6.5, or on the OLED.
- **A second-screen HUD:** keep the LCD for the game, and move the lives, a timer or the best score onto the OLED.
- **Tilt meter:** draw a spirit level on the OLED, a bubble that slides as you tilt the Nunchuk.
- **Two-player mode:** PeeMo's D-pad moves one square, the Nunchuk moves a second one. Use `Buttons(sources=[NunchukPad(nunchuk)])` to give the Nunchuk its own `Buttons` object for player 2.
- **Swing to attack:** use the shake detector from §7.5 as the "attack" button in a game.



### Chapter 8:

#### 8.1: Saving Data - The microSD Card

Here is a surprise: your program **can't write to the `CIRCUITPY` drive** while PeeMo is plugged into a computer. Your computer "owns" that drive, and CircuitPython protects it from being changed by two sides at once.

So where do we save a **high score**, a **game save**, or a **log** of sensor readings? On the **microSD card**! PeeMo's card slot is connected over **SPI**, the same kind of bus the screen uses.

![8.1.1 - SD_Location](assets/8.1.1%20-%20SD_Location.png)

##### 📍 SD Card Pin Mapping

| SD Card      | Pico 2 / 2W Pin | Name in `board`          |
| ------------ | ------------ | ------------------------ |
| SCK          | **GP10**     | `board.SD_SCK`           |
| MOSI         | **GP11**     | `board.SD_MOSI`          |
| MISO         | **GP8**      | `board.SD_MISO`          |
| CS           | **GP9**      | `board.SD_CS`            |
| Card Detect  | **GP12**     | `board.SD_CARD_DETECT`   |

> 💡 Note:
> Use a **microSDHC card**, formatted as **FAT32** (most cards out of the packaging already are). Very old cards of **512 MB or less** may not be recognised at all. Insert the card **before** powering PeeMo.

#### 8.2: Looking at the Card

Insert a card and press PeeMo's **RESET** button. CircuitPython 11 looks after PeeMo's SD card for you: the card turns up **all by itself**, as a new drive on your computer, and as the `/sd` folder for your programs. Run:

```python
import os
import storage

try:
    storage.getmount("/sd")        # is a card mounted at /sd?
    print("Files on the SD card:", os.listdir("/sd"))
except OSError:
    print("No SD card mounted.")
    print("Is it inserted? Insert it, then press RESET.")
```

##### 🧪 Key Concepts

- **Automount** - CircuitPython 11 mounts PeeMo's card at **`/sd`** for you when it starts.
- `storage.getmount("/sd")` - Asks "is a card mounted at `/sd`?". If nothing is, it raises an `OSError`, and our `except` prints the hint instead.
- `os.listdir("/sd")` - Lists the files on the card.

> 💡 Note:
> While your computer is reading the card, PeeMo's screen can **lag** a little, because the Pico 2 / 2W is busy sending the card's data over USB. It's worst just after you plug in, when your computer looks through the whole card (on a **Mac**, Spotlight indexes it). Ejecting the card's drive on your computer stops it, and keeping the card **private** (§8.4) avoids it completely.

> 💡 Note:
> Seeing only **`placeholder.txt`**? That file is **not** on your card. `CIRCUITPY` itself has an empty `sd` folder (with `placeholder.txt` in it) waiting for a card. When a card is mounted, it covers that folder and you see the card's files instead. So `placeholder.txt` means **no card is mounted**. That's why we ask `storage.getmount()` and not just "is there an `sd` folder?".

#### 8.3: A High Score that Survives Power-Off

Now let's **save** something! This program **remembers how many times PeeMo has been started**, even after you unplug it. Swap "boots" for "high score" and you have exactly what a game needs.

The card is normally already mounted, so the program goes straight to saving. Just in case it isn't, the program first **mounts** it itself: it tells CircuitPython to show the card as the `/sd` folder.

```python
import os
import board
import busio
import sdcardio
import storage

try:
    storage.getmount("/sd")              # already mounted? then nothing to do
except OSError:                          # not mounted yet: mount it ourselves
    spi = busio.SPI(board.SD_SCK, MOSI=board.SD_MOSI, MISO=board.SD_MISO)
    sd = sdcardio.SDCard(spi, board.SD_CS)
    storage.mount(storage.VfsFat(sd), "/sd")

FILE = "/sd/boots.txt"

# Read the old number (or start at 0 if the file doesn't exist yet)
try:
    with open(FILE, "r") as f:
        boots = int(f.read())
except (OSError, ValueError):
    boots = 0

boots += 1

# Write the new number back to the card
with open(FILE, "w") as f:
    f.write(str(boots))

print("PeeMo has been started", boots, "times")
```

Run it, then press `Ctrl+D` a few times (or press **RESET**): the number keeps counting up. Now open the card's drive on your computer: `boots.txt` is there, an ordinary text file!

> 💡 Note:
> Your computer can **open** `boots.txt` but not change it, and you can't copy files onto the card's drive either: it is **read-only** on your computer. To put **your own files** on the card (music, pictures, game levels for your programs to read), take the card out of PeeMo and use a **card reader**. §8.4 explains why.

##### 🧪 Key Concepts

- `storage.getmount("/sd")` - Checks whether a card is already mounted there, so we don't mount it twice.
- `busio.SPI(sck, MOSI, MISO)` - The SPI bus to the card.
- `sdcardio.SDCard(spi, cs)` - The SD card itself.
- `storage.mount(storage.VfsFat(sd), "/sd")` - Makes the card appear as the `/sd` folder.
- `open(path, "r")` / `open(path, "w")` - Open a file for **r**eading or **w**riting (`"w"` replaces the old content).
- `with ... as f:` - Closes the file automatically when done, so the data is really saved.
- `try` / `except` - The very first time, the file doesn't exist yet: instead of crashing, we start from `0`.

#### 8.4: Keeping the Card Private (Optional)

##### 🔀 Two Ways to Use the Card

So far, CircuitPython has **shared** the card: your programs write to it, and your computer can look. You can also keep the card **private** to PeeMo. In both ways, **your programs can write to the card**. The difference is what your **computer** gets to see. You choose with one line in `settings.toml`:

| Way | `settings.toml` | The card... | Good for |
| --- | --------------- | ----------- | -------- |
| **Shared** (the default) | nothing to add | is mounted **automatically** as the `/sd` folder, **and** shows up on your computer as a **read-only** drive | saving high scores and logs, and peeking at them from your computer |
| **Private** | `CIRCUITPY_SDCARD_USB = false` | is **hidden** from your computer; your program mounts it itself | squeezing every bit of performance out of PeeMo: only PeeMo touches the card |

Why can't your computer write to the card? It's the same rule as for `CIRCUITPY`, the other way round: if two sides could write to one card at the same moment, they could scramble its files. So CircuitPython lets only **one** side write, and for the SD card that side is **your programs**.

> 💡 Note:
> To put **your own files** on the card (music, pictures, game levels for your programs to read), take the card out of PeeMo and use a **card reader** on your computer.

##### 🔒 Making the Card Private

1. Open `settings.toml` on the `CIRCUITPY` drive and add this line:

   ```toml
   CIRCUITPY_SDCARD_USB = false
   ```

   Type `false` exactly like that: lowercase, with no quotes. 

2. Save, then press PeeMo's **RESET** button (§1.4). `Ctrl+D` is not enough here: this setting is only read when PeeMo fully starts.

The card's drive no longer appears on your computer, and CircuitPython **no longer mounts the card for you**. That changes two things:

- §8.3 still works, because it mounts the card itself when needed.
- §8.2 now says **"No SD card mounted"**: it only checks, it doesn't mount. To look at a private card, mount it first:

```python
import os
import board
import busio
import sdcardio
import storage

try:
    storage.getmount("/sd")              # already mounted? then nothing to do
except OSError:                          # private card: mount it ourselves
    spi = busio.SPI(board.SD_SCK, MOSI=board.SD_MOSI, MISO=board.SD_MISO)
    sd = sdcardio.SDCard(spi, board.SD_CS)
    storage.mount(storage.VfsFat(sd), "/sd")

print("Files on the SD card:", os.listdir("/sd"))
```

To share the card again, delete the `CIRCUITPY_SDCARD_USB = false` line and press **RESET**.



### Chapter 9:

#### 9.1: 🏆 Putting It All Together - Challenge Ideas

You now have every PeeMo skill. Combine them into a mini-project:

- **Star Collector Deluxe:** add a 30-second countdown to your §6.5 game, and save the **high score** to the SD card (§8.3) so it survives power-off.
- **Reaction Game:** show "WAIT...", then after a random delay show "GO!" and play a beep. Measure how fast the player presses A, and show the time on screen.
- **Pocket Synth:** turn the ten buttons into a ten-note keyboard (§5.4), with the D-pad changing the octave.
- **Jukebox:** copy some `.wav` files onto the SD card (with a card reader) and play them through the speaker with `audiocore.WaveFile` and `audiobusio.I2SOut`. Use the D-pad to pick a song.
- **Tilt Maze:** steer a ball through a maze by tilting the Nunchuk (§7.6), with walls drawn as picogame rectangles.
- **Sensor Dashboard:** plug in a Grove sensor and draw its readings as a live bar graph with `vectorio` rectangles (§4.3).

Mix the chapters, break things, and try again, that is exactly how makers learn. Happy building! 🎮



### Chapter X: Appendix

#### 10.1: 🎼 MIDI Note Numbers

`synthio` (§5.3) and `picogame_synth` (§6.5) pick notes by their **MIDI note number**. Middle C (**C4**) is `60`, each semitone adds `1`, and each **octave** adds `12`.

| Note | Octave 3 | Octave 4 | Octave 5 | Octave 6 |
| ---- | -------- | -------- | -------- | -------- |
| C    | 48       | 60       | 72       | 84       |
| C#   | 49       | 61       | 73       | 85       |
| D    | 50       | 62       | 74       | 86       |
| D#   | 51       | 63       | 75       | 87       |
| E    | 52       | 64       | 76       | 88       |
| F    | 53       | 65       | 77       | 89       |
| F#   | 54       | 66       | 78       | 90       |
| G    | 55       | 67       | 79       | 91       |
| G#   | 56       | 68       | 80       | 92       |
| A    | 57       | 69       | 81       | 93       |
| A#   | 58       | 70       | 82       | 94       |
| B    | 59       | 71       | 83       | 95       |

So the TomatoCube welcome melody E5, D5, F#4 is `76`, `74`, `66`. Need a frequency instead? `synthio.midi_to_hz(69)` gives `440.0`, the note **A4**.

#### 10.2: ⚙️ `settings.toml` Reference

| Setting              | Example                 | What it does                                           |
| -------------------- | ----------------------- | ------------------------------------------------------ |
| `PICOGAME_BUTTONS`   | `"UP=GP17 DOWN=GP18 ..."` | Which pin is which picogame button. Menu is `SELECT`. |
| `PICOGAME_PULL`      | `"up"`                  | Buttons are active-low with internal pull-ups.         |
| `PICOGAME_I2S_DAC`   | `"plain"`               | Use the I²S amplifier as a simple 3-wire output.       |
| `PICOGAME_DEBUG`     | `1`                     | Print picogame diagnostic messages to the serial console. Remove when not needed. |
| `CIRCUITPY_SDCARD_USB` | `false`              | Don't share the SD card with your computer, so your programs can write to it (§8.3). Leave it out to share the card (the default). |

#### 10.3: 🔧 Troubleshooting

| Problem                                       | Try this                                                     |
| --------------------------------------------- | ------------------------------------------------------------ |
| PeeMo is frozen and doesn't react            | Press the **RESET** button on PeeMo's rear side (§1.4). |
| No `CIRCUITPY` drive appears                  | Use a **data** USB cable. Re-flash **CircuitPython 11 for PeeMo** (§2.2). |
| `AttributeError: 'module' object has no attribute 'BUTTON_A'` | You are running CircuitPython for a different board (e.g. the plain Pico 2 / 2W). Flash **CircuitPython 11 for PeeMo** (§2.2). |
| `ImportError: no module named 'picogame'`     | You are running CircuitPython 10 or older. Flash **CircuitPython 11 for PeeMo** (§2.2). |
| `ImportError: no module named 'picogame_input'` | The picogame helper libraries are missing. Copy the Starter Pack's `lib/` files into `CIRCUITPY/lib/` (§2.4). |
| `ValueError: incompatible .mpy file`          | A library was made for a different CircuitPython version. Use the **Bundle for Version 11.x** and the latest Starter Pack (§2.4). |
| A button never reacts                         | Run the button test in §3.2. If one button never shows up, check its solder joints. |
| picogame buttons don't respond                | Check that `settings.toml` is in the **root** of `CIRCUITPY`, not inside `lib/`. |
| No sound                                      | Add `PICOGAME_DEBUG = 1` to `settings.toml` and read the message in Thonny's console (§6.5). |
| No `/sd` folder / `OSError` when mounting the SD card | Check the card is inserted and formatted as FAT32, then press **RESET** (§1.4). |
| `OSError: [Errno 30] Read-only filesystem` on `/sd` | The card is shared with your computer. Add `CIRCUITPY_SDCARD_USB = 0` to `settings.toml` and press **RESET** (§8.3). |
| `RuntimeError: No pull up found on SDA or SCL` | Nothing is answering on the Grove socket. Check the Grove cable to the Ketchup Pack (§7.3). |
| `ValueError: No I2C device at address: 0x52`   | The Nunchuk isn't found. Push its plug fully into the Ketchup Pack's Nunchuk socket (§7.3), then run the scan in §7.2. |
| `ValueError: No I2C device at address: 0x3c`   | The OLED isn't found. Check the Grove cable to the Ketchup Pack, then run the scan in §7.2. |
| `OSError: [Errno 2]` mentioning `font5x8.bin`   | The OLED's font file is missing. Copy `font5x8.bin` to the **root** of `CIRCUITPY` (§7.3). |
| `OSError: [Errno 30] Read-only filesystem` (not on `/sd`) | You tried to write to `CIRCUITPY`. Save to the SD card instead (Chapter 8). |
