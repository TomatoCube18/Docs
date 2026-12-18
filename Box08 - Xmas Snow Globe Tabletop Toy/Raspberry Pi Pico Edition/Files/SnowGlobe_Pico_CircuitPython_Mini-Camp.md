## 🎄 Raspberry Pi Pico (CircuitPython) X'MAS SnowGlobe Table-Top Toy - Mini-Camp

*Compatible with all Raspberry Pi Pico variants: Pico, Pico W, Pico 2 and Pico 2 W*

Last Updated: 18th Dec 2026

### Chapter 1:

#### 1.1: Introduction to CircuitPython Programming

In this mini-camp, we will learn **CircuitPython** using the **X'MAS SnowGlobe Table-Top Toy for Raspberry Pi Pico**! This is a hands-on, easy-to-follow guided workshop for **Python** users who are curious about **physical computing** and how Python can be used in that field. If you've used Python before, you're already ahead! Now it's time to make your code interact with the real world: **sensors**, **LEDs**, **sound**, and much, much more.

By the end of this guide, you'll be able to program your **fully programmable** X'MAS SnowGlobe Table-Top Toy, complete with lights and sound effects.



#### 1.2: What is CircuitPython?

**CircuitPython** is a version of Python designed to run on resource-constrained microcontrollers - small computers embedded inside everyday devices. Developed by Adafruit, CircuitPython brings Python's simplicity to all kinds of maker-friendly hardware projects.

##### 🔑 Key Features:

- Live coding: just edit and save `code.py` to run your changes.
- No compiler or special toolchain needed.
- Strong hardware library support (LEDs, buttons, NeoPixels, HID, sensors, audio...)

##### 🐍 CircuitPython vs Python

While the syntax is similar to standard Python 3, CircuitPython uses special modules to interact with various hardware peripherals:

- `board` - pin mapping (e.g. `board.GP13`)
- `digitalio`, `analogio`, `pwmio` - for physical I/O
- `neopixel`, `audiomp3`, `adafruit_displayio_ssd1306` - CircuitPython libraries for peripherals (hold your horses, we will be looking at all of them!)



### Chapter 2:

#### 2.1: CircuitPython Quick Start Guide with Thonny IDE:

##### 2.1.1: 🧰 What You'll Need to Get Started:

- **X'MAS SnowGlobe Table-Top Toy for Raspberry Pi Pico** with any **official Raspberry Pi Pico** development board (see the table below).
- Micro-USB cable
- Thonny IDE (Download: https://thonny.org)
- (Optional, for manual installation) The CircuitPython firmware for your board (see the table below).

##### 🍓 Supported Raspberry Pi Pico Boards

The SnowGlobe works with all four official Pico boards. They share the same pinout, and none of the pins used in this guide are taken by the wireless chip on the "W" boards, so every example in this guide runs unchanged on all of them. The only difference is the CircuitPython firmware (UF2) you install:

| Pico Board         | Chip   | CircuitPython Download                                                     | Thonny Variant              |
| ------------------ | ------ | -------------------------------------------------------------------------- | --------------------------- |
| Raspberry Pi Pico   | RP2040 | [raspberry_pi_pico](https://circuitpython.org/board/raspberry_pi_pico/)     | Raspberry Pi Pico / Pico H  |
| Raspberry Pi Pico W | RP2040 | [raspberry_pi_pico_w](https://circuitpython.org/board/raspberry_pi_pico_w/) | Raspberry Pi Pico W / Pico WH |
| Raspberry Pi Pico 2   | RP2350 | [raspberry_pi_pico2](https://circuitpython.org/board/raspberry_pi_pico2/)   | Raspberry Pi Pico 2         |
| Raspberry Pi Pico 2 W | RP2350 | [raspberry_pi_pico2_w](https://circuitpython.org/board/raspberry_pi_pico2_w/) | Raspberry Pi Pico 2 W       |

> 💡 Note:
> Make sure you install the firmware that matches your exact board. A Pico W firmware will not run on a Pico 2 W, and vice versa.


##### 2.1.2: 🚀 Install CircuitPython on Your Pico (RP2040 or RP2350)

###### [Option A]: Install CircuitPython Manually

1. **Enter Bootloader Mode**
   - Hold the **BOOTSEL** button on your Raspberry Pi Pico development board.
   - While holding the **BOOTSEL** button, press **RESET** to reset the Pico - the **RESET** button is located on the bottom of the carrier board.
   - Release the **BOOTSEL** button.
   - A new USB drive will appear: **`RPI-RP2`** for the Pico / Pico W (RP2040), or **`RP2350`** for the Pico 2 / Pico 2 W (RP2350).

2. **Copy the CircuitPython UF2**
   - Download the latest stable CircuitPython UF2 for your board from Adafruit's official site, using the links in the table above.
   - Drag and drop it onto the `RPI-RP2` (or `RP2350`) drive.
   - ✅ The board will reboot and mount as `CIRCUITPY`.



###### [Option B]: Install CircuitPython via Thonny

1. Plug your **X'MAS SnowGlobe Table-Top Toy for Raspberry Pi Pico**, fitted with any **official Raspberry Pi Pico** board, into your computer via USB.
   - (Hold **BOOTSEL** while plugging it in, but only if you're flashing it for the first time.)
2. Open **Thonny IDE**.
3. Go to **Tools > Options > Interpreter**.
4. Set:
   - **Interpreter**: `CircuitPython (generic)`
5. If CircuitPython isn't installed yet, click **Install or update CircuitPython (UF2)** at the bottom of the window, then:
   - Choose the variant that matches the Pico board fitted to the carrier board, e.g. "Raspberry Pi Pico / Pico H", "Raspberry Pi Pico W / Pico WH", "Raspberry Pi Pico 2" or "Raspberry Pi Pico 2 W".
   - Choose the CircuitPython version (version 11.0.0 is the latest stable release at the time of writing).
   - Click **Install**.

✅ Your board will reboot and appear as a `CIRCUITPY` USB drive.

![2.1.2.1 - BootSel_Button](assets/2.1.2.1%20-%20BootSel_Button.png)



#### 2.2: 👋🏻 Digital Output/Hello-World - Blinking an LED (GPIO16)

Before we embark on our full journey into CircuitPython, let's do a quick and simple test to verify that everything, both hardware and software, is set up correctly. We'll start with something simple: blinking the user LED on `GPIO 16`, the "Hello World" of the embedded hardware world.

In this section, we will cover how to access your board's pins through CircuitPython.

<img src="assets/2.2.1%20-%20LED1_Location.png" alt="2.2.1 - LED1_Location" width="500" height="auto"/>


##### 🔌 Wiring of LED1 (GPIO16) to the Pico Dev Board

The LED pinout is as follows:

| LED1        | Connect to Pico                |
| ----------- | ------------------------------ |
| Anode (+)   | **3.3V** (with a 1kΩ resistor) |
| Cathode (-) | **GPIO 16**                    |

> 💡 Note:
> Because the LED's cathode is connected to the GPIO pin, the LED is **active-low**: it lights up when the pin is driven `LOW` (`False`) and turns off when the pin is driven `HIGH` (`True`).


🔧 In the code entry section of the `Thonny` IDE, insert the following code:

```python
import board
import digitalio
import time

# Configure GP16 as an output pin
led1 = digitalio.DigitalInOut(board.GP16)
led1.direction = digitalio.Direction.OUTPUT

while True:
    led1.value = True   # Pin HIGH -> LED off (active-low)
    time.sleep(0.5)
    led1.value = False  # Pin LOW -> LED on
    time.sleep(0.5)
```

#####  🧪 Key Functions:

- `digitalio.DigitalInOut()` - Access a digital pin of the MCU
- `Direction.OUTPUT` - Set the MCU pin as an output
- `led.value = True/False` - Control the voltage on the pin: `True` is `HIGH` (3.3V) and `False` is `LOW` (0V)

Hit `F5` or the green Run button on the toolbar to run the script on the board's CircuitPython interpreter. If everything works correctly, the user LED connected to **GPIO 16** should start blinking every half-second!

> 💡 Note:
> Running a script from Thonny does not store it permanently. To make your program run every time the SnowGlobe powers up, save it to the `CIRCUITPY` drive as `code.py` (see "Naming Your Program File" below).

> 💡 Note:
> To see all the available board-specific objects and pins for your board, run the following commands in the REPL console (`>>>`):
>
> ```python
> import board
> dir(board)
> ```



##### ㊔ Naming Your Program File:

CircuitPython looks for a code file on the board to run. There are four options: `code.txt`, `code.py`, `main.txt` and `main.py`. CircuitPython looks for these files, in that order, and runs the first one it finds.

While `code.py` is the recommended name for your code file, it is important to know that the other options exist.



#### 2.3: 👋🏻 Sending a Message to the User - Hello World (Serial Console)

One of the staples of CircuitPython (and programming in general!) is something called a "print statement". This is a line you include in your code that causes your code to output text. A print statement in CircuitPython (and Python) looks like this:

`print("Hello, world!")`

This line in your `code.py` would result in:

`Hello, world!`

However, these print statements need somewhere to be displayed. That's where the serial console comes in!

The serial console receives the output your CircuitPython board sends over USB and displays it so you can see it.



🔧 In the code entry section of the `Thonny` IDE, insert the updated code:

```python
import board
import digitalio
import time

# Configure GP16 as an output pin
led = digitalio.DigitalInOut(board.GP16)
led.direction = digitalio.Direction.OUTPUT

while True:
    print("Hello, CircuitPython!")
    led.value = True   # Turn off
    time.sleep(0.5)
    led.value = False  # Turn on
    time.sleep(0.5)
```

##### 🧪 Key Functions

 - `print()` - Sends text to the serial console (REPL) so the designer can read it

In the CircuitPython environment, the `print()` function is a simple yet indispensable debugging tool during embedded development. It provides real-time feedback directly through the serial console (REPL) over USB, without the need for external hardware or debuggers. It allows designers to monitor sensor readings, input states, variable values and program flow, making it easier to diagnose issues and verify the logic of the code.



#### 2.4: Analog Output - LED Fading

Most GPIO pins on the Raspberry Pi Pico operate using **digital signals**: either ON (3.3V) or OFF (0V). However, many real-world devices require **analog signals**, which can vary smoothly over a range of values. To approximate analog behavior, we use **Pulse Width Modulation (PWM)**, a modulation technique in which the width of the pulse is varied while the frequency is kept constant.

By rapidly switching a digital signal between ON and OFF, PWM simulates an analog output. Adjusting the ratio of ON-time to OFF-time (the **duty cycle**) changes the LED's brightness.




###### 0% Duty Cycle (PWM on a 0 ~ 3.3V Scale)

<svg width="600" height="100" style="zoom: 75%;" >
  <!-- 0V Line -->
  <line x1="0" y1="80" x2="600" y2="80" stroke="black" stroke-width="1" />
  <!-- 0% duty (always low) -->
  <polyline points="
    0,80 600,80
  " fill="none" stroke="blue" stroke-width="2" />
  <!-- Voltage labels -->
  <text x="0" y="15" font-size="12">3.3V</text>
  <text x="0" y="90" font-size="12">0V</text>
</svg>

###### 25% Duty Cycle

<svg width="600" height="100" style="zoom: 75%;">
  <!-- 0V Line -->
  <line x1="0" y1="80" x2="600" y2="80" stroke="black" stroke-width="1" />
  <!-- Average voltage line at 25% -->
  <line x1="0" y1="65" x2="600" y2="65" stroke="green" stroke-width="1" stroke-dasharray="5,5" />
  <text x="80" y="60" font-size="10" fill="green">Average ~0.825V</text>
  <!-- 25% duty -->
  <polyline points="
    0,80 0,20 50,20 50,80 200,80 200,20 250,20 250,80 400,80 400,20 450,20 450,80 600,80
  " fill="none" stroke="blue" stroke-width="2" />
  <!-- Voltage labels -->
  <text x="0" y="15" font-size="12">3.3V</text>
  <text x="0" y="90" font-size="12">0V</text>
</svg>

###### 50% Duty Cycle

<svg width="600" height="100" style="zoom: 75%;">
  <!-- 0V Line -->
  <line x1="0" y1="80" x2="600" y2="80" stroke="black" stroke-width="1" />
  <!-- Average voltage line at 50% -->
  <line x1="0" y1="50" x2="600" y2="50" stroke="orange" stroke-width="1" stroke-dasharray="5,5" />
  <text x="10" y="45" font-size="10" fill="orange">Average ~1.65V</text>
  <!-- 50% duty -->
  <polyline points="
    0,80 0,20 100,20 100,80 200,80 200,20 300,20 300,80 400,80 400,20 500,20 500,80 600,80
  " fill="none" stroke="blue" stroke-width="2" />
  <!-- Voltage labels -->
  <text x="0" y="15" font-size="12">3.3V</text>
  <text x="0" y="90" font-size="12">0V</text>
</svg>

###### 75% Duty Cycle

<svg width="600" height="100" style="zoom: 75%;">
  <!-- 0V Line -->
  <line x1="0" y1="80" x2="600" y2="80" stroke="black" stroke-width="1" />
  <!-- Average voltage line at 75% -->
  <line x1="0" y1="35" x2="600" y2="35" stroke="red" stroke-width="1" stroke-dasharray="5,5" />
  <text x="160" y="30" font-size="10" fill="red">Average ~2.475V</text>
  <!-- 75% duty -->
  <polyline points="
    0,80 0,20 150,20 150,80 200,80 200,20 350,20 350,80 400,80 400,20 550,20 550,80 600,80
  " fill="none" stroke="blue" stroke-width="2" />
  <!-- Voltage labels -->
  <text x="0" y="15" font-size="12">3.3V</text>
  <text x="0" y="90" font-size="12">0V</text>
</svg>

###### 100% Duty Cycle

<svg width="600" height="100" style="zoom: 75%;">
  <!-- 3.3V Line -->
  <line x1="0" y1="20" x2="600" y2="20" stroke="black" stroke-width="1" />
  <!-- 100% duty (always high) -->
  <polyline points="
    0,20 600,20
  " fill="none" stroke="blue" stroke-width="2" />
  <!-- Voltage labels -->
  <text x="0" y="15" font-size="12">3.3V</text>
  <text x="0" y="90" font-size="12">0V</text>
</svg>


```python
import board
import pwmio
import time

# Configure GP16 as a PWM output pin
led = pwmio.PWMOut(board.GP16, frequency=5000, duty_cycle=0)

while True:
    for i in range(65535, 0, -512):
        led.duty_cycle = i
        time.sleep(0.01)
    for i in range(0, 65535, 512):
        led.duty_cycle = i
        time.sleep(0.01)

```

###### 🧪 Key Functions:

- `PWMOut()` - Configure a pin for PWM output
- `duty_cycle` - Controls the brightness of the LED. Because LED1 is active-low, `0` = full brightness and `65535` = off.



### Chapter 3:

#### 3.1: Capacitive Input Interaction - Detecting Touch

The Pico carrier board has two dedicated capacitive touch-sensing ICs. This means we can detect when a student lightly touches the touch-sensitive screws with a finger.

Your body acts like a small capacitor, and the sensor chip senses this tiny change in electrical charge. In this activity, touching the touch-sensitive screws will toggle the state of two LEDs on the board. This creates a simple, intuitive interaction:

- Touch-sensitive screw → touch IC detects the change → MCU reads the signal → LED toggles ON/OFF

<img src="assets/3.1.1%20-%20Touch_Sensing.png" alt="3.1.1 - Touch_Sensing" width="500" height="auto"/>


##### 🔌 Wiring of LED2 (GPIO17), LED3 (GPIO18) & the Cap-Touch Inputs to the Pico Dev Board

The LED & cap-touch pinout is as follows:

| LED & Cap-Touch | Connect to Pico |
| --------------- | --------------- |
| **LED2**        | **GPIO 17**     |
| **LED3**        | **GPIO 18**     |
| **Touch1**      | **GPIO 6**      |
| **Touch2**      | **GPIO 7**      |

🔧 In the code entry section of the `Thonny` IDE, insert the following code:

```python
import time
import board
import digitalio

# Configure GP17 & GP18 as output pins
led1 = digitalio.DigitalInOut(board.GP17)
led1.direction = digitalio.Direction.OUTPUT
led1.value = False

led2 = digitalio.DigitalInOut(board.GP18)
led2.direction = digitalio.Direction.OUTPUT
led2.value = False

# Configure GP6 & GP7 as input pins (both are active-low)
btn1 = digitalio.DigitalInOut(board.GP6)
btn1.direction = digitalio.Direction.INPUT
btn1.pull = digitalio.Pull.UP

btn2 = digitalio.DigitalInOut(board.GP7)
btn2.direction = digitalio.Direction.INPUT
btn2.pull = digitalio.Pull.UP

# Track last states for edge detection
last_btn1 = True  # pull-up idle = True
last_btn2 = True

print("Ready: GP6 toggles GP17, GP7 toggles GP18")

while True:
    # -------- BUTTON 1 (GP6 → GP17) --------
    current1 = btn1.value
    if last_btn1 and not current1:       # detect falling edge (press)
        led1.value = not led1.value      # toggle LED
        print("GP6 pressed → Toggle GP17")
    last_btn1 = current1

    # -------- BUTTON 2 (GP7 → GP18) --------
    current2 = btn2.value
    if last_btn2 and not current2:       # detect falling edge (press)
        led2.value = not led2.value      # toggle LED
        print("GP7 pressed → Toggle GP18")
    last_btn2 = current2

    time.sleep(0.02)  # prevent busy-wait

```

##### 🧪 Key Functions:

- `DigitalInOut(board.GPxx)` - Access a GPIO pin on the Raspberry Pi Pico.
- `pull = Pull.UP` - Activates the internal pull-up resistor, making the input **idle = HIGH** and **pressed/touched = LOW**.
- **Edge detection logic** (`last_state` vs `current_state`) - Allows the program to detect a *new* touch event rather than repeated triggers.
- `led.value = not led.value` - Toggles the LED state each time a valid touch is detected.



#### 3.2: Analog Input "Let there be Light" - Detecting Ambient Light Intensity 💡

In this activity, we will measure **ambient light brightness** using an analog light sensor connected to the Pico's ADC (Analog-to-Digital Converter).

The ADC reads a value between **0 → 65535**, representing a voltage from **0 → 3.3V**. As the surrounding light increases, the voltage level rises. This makes it perfect for interactive environmental sensing projects.

<img src="assets/3.2.1%20-%20Light_Sensing.png" alt="3.2.1 - Light_Sensing" width="400" height="auto"/>


##### 🔌 Wiring of the Light Sensor (GPIO26) to the Pico Dev Board

The light sensor pinout is as follows:

| Light Sensor | Connect to Pico |
| ------------ | --------------- |
| Signal       | **GPIO 26**     |

🔧 In the code entry section of the `Thonny` IDE, insert the following code:

```python
import time
import board
import digitalio
import analogio

# Configure GP17 as an output pin
led1 = digitalio.DigitalInOut(board.GP17)
led1.direction = digitalio.Direction.OUTPUT

# Configure GP26 as an analog input pin
light = analogio.AnalogIn(board.GP26)

def analog_voltage(channel):
    return (channel.value * 3.3) / 65535

# Timer for 500ms reading
last_read_time = time.monotonic()

while True:

    now = time.monotonic()
    if now - last_read_time >= 0.5:  # 500 ms
        raw = light.value
        voltage = analog_voltage(light)
        print(f"Light Sensor ADC raw={raw}  approx_voltage={voltage:.3f} V")
        last_read_time = now
        
        if raw < 1000:
            led1.value = 0
        else:
            led1.value = 1

    time.sleep(0.02)  # CPU relief

```

##### 🧪 Key Functions:

- `analogio.AnalogIn(board.GP26)` - Reads the analog voltage from an ADC-capable pin.
- `.value` - Returns a 16-bit ADC reading (0-65535).
- `analog_voltage()` - Converts raw ADC values into a human-readable voltage (approx. 0-3.3V).
- `time.monotonic()` - Provides stable timing for periodic sensor reads (it never jumps backwards, unlike a wall clock).
- `time.sleep(0.02)` - Gives the CPU a short rest between loop iterations.



### Chapter 4:

#### 4.1: Onboard I²S DAC Amplifier & Speaker - Sound Generation

**Everyone loves making sound** (or noise)! **Sound and music are produced** when an object **vibrates**, creating a varying pressure wave. This pressure wave causes the particles in the surrounding medium, such as the air around us, to **vibrate** too.
As these particles **vibrate**, they push on the particles next to them, carrying the **sound** further and further away **through** the medium.

##### 🎶 How Tone Generation Works

In the microcontroller world, simple **audio tones** are often generated by toggling a GPIO pin rapidly to create a square wave. This wave then drives a **speaker** through an **amplifier**, which converts the electrical pulses into audible sound.

The **frequency** of the wave determines the pitch (note), and the **duration** determines how long it plays. On the SnowGlobe, instead of toggling a pin ourselves, we use CircuitPython's `synthio.Synthesizer` to generate the tone and `audiobusio.I2SOut` to send it as digital audio to the onboard I²S DAC + amplifier.



##### 🔌 Wiring of the I²S Amplifier & Speaker to the Raspberry Pi Pico

The amplifier / I²S pinout is as follows:

| Onboard I²S DAC + Amplifier & Speaker | Connect to Raspberry Pi Pico |
| ------------------------------------- | ---------------------------- |
| **I²S Bit Clock (BCLK)**              | **GPIO 14**                  |
| **I²S Word Select (LRCLK / WS)**      | **GPIO 15**                  |
| **I²S Data**                          | **GPIO 13**                  |



🔧 In the code entry section of the `Thonny` IDE, insert the following code. We will reproduce the welcome melody found in many of TomatoCube's creations using CircuitPython:

```python
import board
import time
import audiobusio
import synthio

# Create I2SOut object on GP13/14/15 for audio output
i2s = audiobusio.I2SOut(
    bit_clock=board.GP14,
    word_select=board.GP15,
    data=board.GP13
)

# Create a basic synthesizer
synth = synthio.Synthesizer(sample_rate=22050)
i2s.play(synth)

def play_tone(frequency, duration_ms):
    # Create a note on the fly
    note = synthio.Note(frequency=frequency, amplitude=0.5)
    synth.press(note)
    time.sleep(duration_ms / 1000.0)
    synth.release(note)
    time.sleep(0.01)  # Short rest between notes

# TomatoCube Welcome melody (E5, D5, F#4)
play_tone(659, 90)  # NOTE_E5
time.sleep(0.01)
play_tone(587, 90)  # NOTE_D5
time.sleep(0.01)
play_tone(370, 90)  # NOTE_FS4
time.sleep(0.01)

```



###### 🧪 Key Concepts (I²S Version)

- `I2SOut(bit_clock, word_select, data)` - Sends **digital audio** to an external I²S DAC/amplifier.
- `synthio.Synthesizer` - Generates audio waveforms for us (no manual square wave needed).
- `synthio.Note(frequency, amplitude)` - Represents one musical note at a given pitch and loudness.
- `synth.press()` / `synth.release()` - Start and stop individual notes.

Upload the above code to your SnowGlobe, and when the board starts, you should hear a short welcome jingle.



###### 📖 How Notes Correspond to Frequencies:

The **frequency** of a note is the number of vibrations (cycles) per second that the sound wave produces. Higher frequencies correspond to higher notes, while lower frequencies correspond to lower notes.

For example:

- **NOTE_A4** (440 Hz) is the reference pitch used to tune musical instruments such as pianos and violins.
- Each **octave** doubles the frequency of the note. So **NOTE_A5** (880 Hz) is the same note as **NOTE_A4**, but one octave higher, producing a higher pitch.
- **NOTE_C4** (261.63 Hz) is commonly known as Middle C, and it is often used as a reference point in music theory.

The table below shows how the pitch of each note relates to its frequency in Hertz (Hz).

| Note | 0     | 1     | 2      | 3      | 4      | 5      | 6       | 7       | 8       |
| ---- | ----- | ----- | ------ | ------ | ------ | ------ | ------- | ------- | ------- |
| C    | 16.35 | 32.7  | 65.41  | 130.81 | 261.63 | 523.25 | 1046.5  | 2093    | 4186    |
| C#   | 17.32 | 34.65 | 69.3   | 138.59 | 277.18 | 554.37 | 1108.73 | 2217.46 | 4434.92 |
| D    | 18.35 | 36.71 | 73.42  | 146.83 | 293.66 | 587.33 | 1174.66 | 2349.32 | 4698.63 |
| D#   | 19.45 | 38.89 | 77.78  | 155.56 | 311.13 | 622.25 | 1244.51 | 2489    | 4978    |
| E    | 20.6  | 41.2  | 82.41  | 164.81 | 329.63 | 659.25 | 1318.51 | 2637    | 5274    |
| F    | 21.83 | 43.65 | 87.31  | 174.61 | 349.23 | 698.46 | 1396.91 | 2793.83 | 5587.65 |
| F#   | 23.12 | 46.25 | 92.5   | 185    | 369.99 | 739.99 | 1479.98 | 2959.96 | 5919.91 |
| G    | 24.5  | 49    | 98     | 196    | 392    | 783.99 | 1567.98 | 3135.96 | 6271.93 |
| G#   | 25.96 | 51.91 | 103.83 | 207.65 | 415.3  | 830.61 | 1661.22 | 3322.44 | 6644.88 |
| A    | 27.5  | 55    | 110    | 220    | 440    | 880    | 1760    | 3520    | 7040    |
| A#   | 29.14 | 58.27 | 116.54 | 233.08 | 466.16 | 932.33 | 1864.66 | 3729.31 | 7458.62 |
| B    | 30.87 | 61.74 | 123.47 | 246.94 | 493.88 | 987.77 | 1975.53 | 3951    | 7902.13 |

- The **top row** shows the **octave** (from 0 to 8).
- The **leftmost column** shows the note names, from **C** to **B**.
- The values inside the table are in **Hertz (Hz)**, the frequency of each note in each octave.





#### 4.2: Playing MP3 Audio with Touch

**Let's go beyond beeps!** Now it's time to play real audio clips. Using CircuitPython's `audiomp3` and `audiobusio` modules, you can play high-quality MP3 sounds directly from your Raspberry Pi Pico-based SnowGlobe.

In this example, we'll play either the `egg-shaker.mp3` or the `harp-ascending.mp3` sound clip when the cap-touch input on `GP6` or `GP7` is touched.

##### 🎧 Get the MP3 Files Needed

Download these example MP3 files and save them directly into your `CIRCUITPY` root directory:

👉 Download [egg-shaker.mp3](assets/egg-shaker.mp3) & [harp-ascending.mp3](assets/harp-ascending.mp3)

> If you use your own MP3 files, remember to update the filenames in the source code before uploading it to your board.



🔧 In the code entry section of the `Thonny` IDE, insert the following code:

```python
import board
import digitalio
import time

import audiobusio
import audiomp3

# Configure GP6 & GP7 as input pins (both are active-low)
btn1 = digitalio.DigitalInOut(board.GP6)
btn1.direction = digitalio.Direction.INPUT
btn1.pull = digitalio.Pull.UP

btn2 = digitalio.DigitalInOut(board.GP7)
btn2.direction = digitalio.Direction.INPUT
btn2.pull = digitalio.Pull.UP

btn1_value = btn1.value
old_btn1_value = btn1.value
btn2_value = btn2.value
old_btn2_value = btn2.value

# --- I2S MP3 playback on GP13/14/15 ---
mp3file1 = "egg-shaker.mp3"
mp3file2 = "harp-ascending.mp3"
i2s = audiobusio.I2SOut(bit_clock=board.GP14, word_select=board.GP15, data=board.GP13)

while True:
    btn1_value = btn1.value
    btn2_value = btn2.value

    # Detect button press (falling edge)
    if not btn1_value and old_btn1_value:
        if not i2s.playing:
            print("Playing egg-shaker.mp3 via I2S...")
            with open(mp3file1, "rb") as f:
                mp3 = audiomp3.MP3Decoder(f)
                i2s.play(mp3)
                while i2s.playing:
                    time.sleep(0.05)            
        else:
            i2s.stop()
    elif not btn2_value and old_btn2_value:
        if not i2s.playing:
            print("Playing harp-ascending.mp3 via I2S...")
            with open(mp3file2, "rb") as f:
                mp3 = audiomp3.MP3Decoder(f)
                i2s.play(mp3)
                while i2s.playing:
                    time.sleep(0.05)            
        else:
            i2s.stop()

    old_btn1_value = btn1_value
    old_btn2_value = btn2_value

    time.sleep(0.02)  # debounce + CPU relief


```

##### 🧪 Key Concepts

- `I2SOut(...)` - Outputs high-quality **digital audio** to an I²S DAC / amplifier.
- `MP3Decoder(f)` - Decodes compressed MP3 data from an open file into raw audio samples on the fly.
- `i2s.play(decoder)` - Streams the decoded audio out over I²S.
- `with open(mp3file, "rb") as f:` - Opens the MP3 file in binary mode and closes it automatically once the clip has finished playing, so the clip starts from the beginning on every touch.

Using the MP3 decoder, the Raspberry Pi Pico sends the decoded audio to the speaker through the I²S amplifier. Touching the left or right screw plays the matching clip from start to finish.



### Chapter 5:

#### 5.1: NeoPixel LED - Addressable RGB LEDs

**Nothing catches the eye like glowing LEDs!** NeoPixels are colorful, programmable RGB LEDs that can display **millions of colors** by adjusting the brightness of their red, green and blue channels. These LEDs are popular in wearables, keyboards and creative lighting projects such as RGB lighting strips.

Our X'MAS SnowGlobe Table-Top Toy has 3 **dedicated RGB NeoPixels**: the first NeoPixel lights up the big star on the tree, and the other 2 illuminate the SnowGlobe's acrylic diffuser.

##### 🌈 How NeoPixels Work

NeoPixels (WS2812-type LEDs) are **intelligent RGB LEDs** with a built-in controller IC, and they can be daisy-chained. Each LED listens to a **precisely timed digital signal**, keeps the first color value it receives, and automatically passes the rest of the data down the chain to the next pixel.

<img src="assets/5.1.1 - NeoPixel_die.png" alt="5.1.1 - NeoPixel_die" width="300" height="auto"/>


In CircuitPython, we use the `neopixel` library, which handles all the timing for us.

You just:

- Specify the pin and the number of LEDs
- Set the brightness
- Call `.fill()`, or assign individual colors using `pixels[n] = (R, G, B)`

>💡 Note:
>You can read more about the data protocol in the [WS2812B official datasheet](https://github.com/TomatoCube18/Lattice_FPGA_MacroKeys/blob/main/Relevant_Docs_DataSheets/WorldSemi-WS2812B-Mini.pdf).




##### 📦 Install the NeoPixel Library

1. Download the [CircuitPython Library Bundle](https://circuitpython.org/libraries). Use the zip file that matches your CircuitPython version (e.g. "Bundle for Version 11.x" for CircuitPython 11).
2. From the bundle's *`lib/`* folder, copy:
   - `neopixel.mpy` & `adafruit_pixelbuf.mpy` → to `CIRCUITPY/lib/`
     *(Create a `lib/` folder if it doesn't exist)*

Your `CIRCUITPY/lib/` folder should now contain:

```bash
/lib/
├── adafruit_pixelbuf.mpy
├── neopixel.mpy
└── ...
```

Without these, you'll get errors when trying to run `neopixel` code.



##### 🔌 Wiring of the NeoPixels to the Raspberry Pi Pico

NeoPixel signal input:

| NeoPixel Input                      | Connect to Raspberry Pi Pico |
| ----------------------------------- | ---------------------------- |
| **DIN** (via voltage level shifter) | **GPIO 20**                  |
| **+5V**                             | 5V (USB)                     |
| **GND**                             | GND                          |

>  💡 Note:
>  The NeoPixels are powered by **5V** (USB voltage).



##### ⚠️ Why Is Level Shifting Needed?

NeoPixels **operate at 5V logic levels**, but the Raspberry Pi Pico outputs signals at **3.3V**. While some NeoPixels might *kind of* work with 3.3V signals, **reliable operation is not guaranteed**.

To solve this, the SnowGlobe peripheral board passes the signal from the Pico's GPIO20 through a **voltage level shifter** that raises it from **3.3V to 5V**, ensuring solid and reliable communication with the NeoPixels.

> 💡 Note:
> Without level shifting, you may see flickering or non-functional LEDs.



🔧 In the code entry section of the `Thonny` IDE, insert the following code. We will make the NeoPixels glow blue, then turn them off, repeatedly (effectively, a fancy blink):

```python
import board
import neopixel
import time

pixel_pin = board.GP20
num_pixels = 3
pixels = neopixel.NeoPixel(pixel_pin, num_pixels, brightness=0.5, auto_write=True)

while True:
    pixels.fill((0, 0, 255))  # Blue
    time.sleep(0.5)
    pixels.fill((0, 0, 0))    # Off
    time.sleep(0.5)

```

##### 🧪 Key Concepts

- `NeoPixel(pin, count)` - Initializes the LED chain
- `.fill((R, G, B))` - Sets the color of all LEDs at once
- `.brightness` - Controls the maximum brightness
- `auto_write=True` - Changes apply immediately

With NeoPixels, you can create animated effects, custom color themes for the SnowGlobe, or light-based feedback for touch inputs. The possibilities are endless!



#### 5.2: Controlling Individual NeoPixels

##### 💫 Concept: List-Based NeoPixel Control

To light an **individual NeoPixel**, you use **indexing** on the NeoPixel object. Each LED in the chain is addressed starting from index `0`.

Here's the structure:

```python
pixels[index] = (R, G, B)
```

- `index` = which LED (0 to n-1)
- `(R, G, B)` = the color tuple (0-255 per channel)


🔧 In the code entry section of the `Thonny` IDE, update with the following code:

```python
import board
import neopixel
import time

pixel_pin = board.GP20
num_pixels = 3
pixels = neopixel.NeoPixel(pixel_pin, num_pixels, brightness=0.5, auto_write=True)

while True:
    for i in range(3):
        pixels[i] = (255, 0, 255)  # Purple
        time.sleep(0.2)
        pixels[i] = (0, 0, 0)    # Turn off

```

This 🕺 disco code lights each LED **one at a time** with a cool purple flash 💜.

> 💡 Note:
>
> If `auto_write` is disabled, you will need to call `pixels.show()` to refresh the NeoPixel colors. Disabling auto-write gives you greater control over the sequencing of the NeoPixels.



#### 5.3: Aurora Ambient Lighting - Colors of the Northern Lights

Instead of lighting the NeoPixels with a solid color or a simple strobing effect, imagine relaxing as the ambient lighting mimics the ever-changing colors of the Northern Lights.

Using the onboard NeoPixels, we will now create a smooth, fading transition between colors inspired by the aurora borealis. Below is a sample color palette with the corresponding color hex codes:

**Aurora Color Palette (Lakeside Aurora Borealis)** (Reference: [paperheartdesign](https://paperheartdesign.com/blog/color-palette-northern-lights))

- \#1d1640
- \#3d276f
- \#001d83
- \#39977f
- \#b4dac3

<img src="assets/5.3.1 - Northern+Lights+4.jpg" alt="LakeSide Aurora" width="500" height="auto"/>





🔧 In the code entry section of the `Thonny` IDE, update with the following code:

```python
import board
import neopixel
import time

# NeoPixel setup
pixel_pin  = board.GP20
num_pixels = 3
pixels     = neopixel.NeoPixel(pixel_pin, num_pixels,
                               brightness=0.4,
                               auto_write=False)

# A little aurora-inspired palette of greens/blues/teals
aurora_palette = [
    ( 29,  22,  64),   # #1d1640
    ( 61,  39, 111),   # #3d276f
    (  0,  29, 131),   # #001d83
    ( 57, 151, 127),   # #39977f
    (180, 218, 195),   # #b4dac3
#     (  0,  30,  60),
#     (  0,  90, 120),
#     (  0, 150, 200),
#     ( 20, 200, 255),
#     ( 80, 255, 200),
#     (  0, 200, 120),
]

# Build a smooth gradient between each pair
gradient = []
steps_per_segment = 20  # more steps = smoother

for start, end in zip(aurora_palette, aurora_palette[1:]):
    sr, sg, sb = start
    er, eg, eb = end
    for step in range(steps_per_segment):
        t = step / steps_per_segment
        # linear interpolation for each channel:
        r = int(sr + (er - sr) * t)
        g = int(sg + (eg - sg) * t)
        b = int(sb + (eb - sb) * t)
        gradient.append((r, g, b))

# close the loop back to the first color so the animation cycles smoothly 
first = aurora_palette[0]
last  = aurora_palette[-1]
for step in range(steps_per_segment):
    t = step / steps_per_segment
    r = int(last[0] + (first[0] - last[0]) * t)
    g = int(last[1] + (first[1] - last[1]) * t)
    b = int(last[2] + (first[2] - last[2]) * t)
    gradient.append((r, g, b))

# Now `gradient` should have 100 colors smoothly blended together to form the aurora.

offset = 0
delay  = 0.05  # seconds per frame (tweak to speed up/slow down)

while True:
    # Light up each of the 3 pixels from a different point in the gradient
    for i in range(num_pixels):
        idx = (offset + i) % len(gradient)
        pixels[i] = gradient[idx]
    pixels.show()

    # Move the “window” along the gradient
    offset = (offset + 1) % len(gradient)
    time.sleep(delay)


```

Feel free to change or add more colors to `aurora_palette`, or tweak `delay` for a different look and feel! Now sit back and relax 💤





### Chapter 6:

#### 6.1: I²C Bus & Controlling the OLED Display

##### 6.1.1: 🐙 I²C Expansion Bus

**I²C** (Inter-Integrated Circuit) is a two-wire serial communication protocol invented by **Philips Semiconductor** (now NXP) in the early 1980s. It is widely used to connect low-speed peripherals such as sensors, displays and EEPROMs to microcontrollers.

I²C stands out because it allows **multiple devices** (both masters and slaves) to share the same two communication lines.



##### 6.1.2: SSD1306-based OLED Display

An OLED screen allows the Raspberry Pi Pico to *show* information instead of only blinking LEDs. This enables richer interactions: menus, sensor values, animations and user instructions. In this chapter, students will learn how to initialize a small I²C OLED display and draw text on it using CircuitPython.


##### 📦 Install the OLED Display Library

1. Download the [CircuitPython Library Bundle](https://circuitpython.org/libraries). Use the zip file that matches your CircuitPython version (e.g. "Bundle for Version 11.x" for CircuitPython 11).
2. From the bundle's *`lib/`* folder, copy:
   - `adafruit_bus_device` (folder), `adafruit_display_text` (folder) & `adafruit_displayio_ssd1306.mpy` → to `CIRCUITPY/lib/`
     *(Create a `lib/` folder if it doesn't exist)*

Your `CIRCUITPY/lib/` folder should now contain:

```bash
/lib/
├── adafruit_bus_device
├── adafruit_display_text
├── adafruit_displayio_ssd1306.mpy
└── ...
```

Without these, you'll get errors when trying to run `OLED` code.



##### 🔌 Wiring of the I²C OLED (GPIO4 & 5) to the Pico Dev Board

This X'MAS SnowGlobe project uses an SSD1306-based OLED panel with a resolution of 128×64 pixels on the peripheral board.

I²C uses just two signal wires, plus a `+3.3V` supply and `ground`:

- **SCL (Serial Clock Line)** - Clock signal generated by the master.
- **SDA (Serial Data Line)** - Bi-directional data line.

| OLED Pin | Connect to Pico |
| -------- | --------------- |
| SDA      | **GP4**         |
| SCL      | **GP5**         |
| VCC      | 3.3V            |
| GND      | GND             |

CircuitPython's `displayio` library handles the drawing system, while `adafruit_displayio_ssd1306` manages the display hardware.



#### 6.2: Initializing the OLED Display

Before the OLED can be used, CircuitPython must:

1. Release old display connections
2. Initialize the I²C bus
3. Scan for connected I²C devices (optional but useful for debugging)
4. Create the SSD1306 display object
5. Create a display "group" to contain text and graphics



#### 6.3: OLED Example - "Hello World!"


```python
import board
import busio

import displayio
import terminalio
from adafruit_display_text import label
from i2cdisplaybus import I2CDisplayBus
import adafruit_displayio_ssd1306

# --- I2C on GP4/GP5 ---
# Release any existing displays to avoid conflicts
displayio.release_displays()

i2c = busio.I2C(board.GP5, board.GP4)    # SCL = GP5, SDA = GP4
while not i2c.try_lock():
    pass
try:
    print(	
        "I2C devices with addresses found:",
        [hex(device_address) for device_address in i2c.scan()],
    )
finally:  # unlock the i2c bus when ctrl-c'ing out of the loop
    i2c.unlock()

# Create the SSD1306 OLED class.
# Our peripheral board's OLED defaults to I2C address 0x3C. Adjust 'device_address' if necessary.
display_bus = I2CDisplayBus(i2c, device_address=0x3C)
WIDTH = 128
HEIGHT = 32  # Change to 64 if needed
BORDER = 5
display = adafruit_displayio_ssd1306.SSD1306(display_bus, width=WIDTH, height=HEIGHT, rotation=180)

# Make the display context
splash = displayio.Group()
display.root_group = splash
# Draw a label
text = "Hello World!"
text_area = label.Label(terminalio.FONT, text=text, color=0xFFFFFF, x=28, y=HEIGHT // 2 - 1)
splash.append(text_area)

# Keep the program running so the text stays on screen
while True:
    pass

```



##### 🧪 Key Concepts

- **`displayio.release_displays()`** - Resets any previously active displays so the OLED can initialize cleanly.
- **`busio.I2C(board.GP5, board.GP4)`** - Creates the I²C connection on pins **GP5 (SCL)** and **GP4 (SDA)**, used to communicate with the OLED.
- **`I2CDisplayBus(i2c, device_address=0x3C)`** - Connects the SSD1306 OLED driver to the Pico via its I²C address (usually **0x3C**).
- **`displayio.Group()`** - A "canvas" that holds everything drawn on the screen: text, shapes and animations.
- **`label.Label(terminalio.FONT, text="Hello")`** - Creates a text object that can be positioned anywhere on the display.

These concepts allow you to draw text and graphics on the OLED, creating visual feedback for touch inputs, menus, alerts or real-time sensor values. Once mastered, the OLED becomes a powerful output tool that brings your project to life!





#### 6.4: What Students Can Try Next

Once the screen is working, students can explore:

##### ✔ Changing text

```python
text_area.text = "New Message!"
```

##### ✔ Moving text around

```python
text_area.x = 0
text_area.y = 10
```

##### ✔ Showing sensor readings (e.g., temperature, touch state)





### Chapter 7:



#### 7.1: What Is a Real-Time Clock (RTC) and Why Do We Need One?

Many electronics projects need **accurate timekeeping** - for logging data, alarms, reminders or timed automation.
Microcontrollers like the Raspberry Pi Pico do *not* keep accurate time by themselves: when power is lost, the internal clock resets.

To solve this, engineers use an **RTC (Real-Time Clock)** chip with a **backup battery**.

One of the most reliable and popular modules, and also the preferred module for our X'MAS SnowGlobe, is the **DS3231**, a temperature-compensated RTC that keeps very accurate time, even over months or years.
Thanks to the **backup battery** on the module, the DS3231 keeps ticking even when the main board is powered off.

<img src="assets/7.1.1%20-%20RTC-3231.jpg" alt="7.1.1 - RTC-3231" width="300" height="auto"/>



##### 📦 Install the DS3231 RTC Library

1. Download the [CircuitPython Library Bundle](https://circuitpython.org/libraries). Use the zip file that matches your CircuitPython version (e.g. "Bundle for Version 11.x" for CircuitPython 11).
2. From the bundle's *`lib/`* folder, copy:
   - `adafruit_ds3231.mpy` and the `adafruit_register` folder (a library the DS3231 driver depends on) → to `CIRCUITPY/lib/`
     *(Create a `lib/` folder if it doesn't exist. `adafruit_bus_device` is also required; you already copied it in Chapter 6.)*

Your `CIRCUITPY/lib/` folder should now contain:

```bash
/lib/
├── adafruit_bus_device
├── adafruit_ds3231.mpy
├── adafruit_register
└── ...
```

This library allows you to:

- Read the current time and date
- Set the time once during initial setup
- Read the temperature from the RTC's internal sensor
- Use alarm functions (optional advanced topic)

Without it, you'll get errors when trying to run `RTC` code.



##### 🔌 Wiring of the I²C Real-Time Clock (RTC) (GPIO4 & 5) to the Pico Dev Board

Just like the OLED display discussed in Chapter 6, the DS3231 communicates using the **I²C bus**.
This means it shares the same **SDA** and **SCL** lines, allowing multiple devices to be connected at once.


<img src="assets/7.1.2%20-%20RTC-location.png" alt="7.1.2 - RTC-location" width="700" height="auto"/>


The module used in this project is a standard, commonly available **DS3231 RTC module**, and the Raspberry Pi Pico carrier board includes a **pre-installed pin header** that the student plugs the RTC module directly into.

##### **RTC I²C Connection Pins**

| DS3231 Pin | Connects to Pico |
| ---------- | ---------------- |
| SDA        | **GP4**          |
| SCL        | **GP5**          |
| VCC        | 3.3V             |
| GND        | GND              |

Both the OLED (SSD1306) and the DS3231 live together on the same I²C bus.
CircuitPython handles this automatically - they simply have different I²C **addresses**.

I²C addresses of the components:

- **SSD1306 OLED** → `0x3C`
- **DS3231 RTC** → `0x68`



#### 7.2: Accessing the RTC Over I²C

Because the DS3231 shares the same I²C bus as the OLED, the initialization steps look familiar:

1. Create an I²C object
2. Scan the bus for devices
3. Create the DS3231 object using that I²C connection

The RTC then becomes accessible as a Python object that behaves like a clock.



#### 7.3: Example - Reading and Displaying the Current Time

This example:

- Initializes I²C
- Connects to the DS3231
- Reads the time every second
- Displays it on the OLED

```python
import time
import board
import busio

import displayio
import terminalio
from adafruit_display_text import label
from i2cdisplaybus import I2CDisplayBus
import adafruit_displayio_ssd1306
import adafruit_ds3231

# --- I2C SETUP ON GP4/GP5 ---
displayio.release_displays()
i2c = busio.I2C(board.GP5, board.GP4)

# Scan for devices (optional, good for debugging)
while not i2c.try_lock():
    pass
print(
    "I2C devices found:",
    [hex(device_address) for device_address in i2c.scan()]
)
i2c.unlock()

# --- OLED DISPLAY INITIALIZATION ---
display_bus = I2CDisplayBus(i2c, device_address=0x3C)
display = adafruit_displayio_ssd1306.SSD1306(display_bus, width=128, height=32, rotation=180)

splash = displayio.Group()
display.root_group = splash

clock_label = label.Label(terminalio.FONT, text="Current Time:", color=0xFFFFFF, x=20, y=13)
splash.append(clock_label)
time_label = label.Label(terminalio.FONT, text="--:--:--", color=0xFFFFFF, x=20, y=25)
splash.append(time_label)

# --- RTC INITIALIZATION ---
rtc = adafruit_ds3231.DS3231(i2c)

# Uncomment this line ONLY ONCE to set the RTC (year, month, day, hour, min, sec, weekday, yearday, isdst):
# rtc.datetime = time.struct_time((2026, 1, 1, 12, 0, 0, 3, -1, -1))

# --- MAIN LOOP ---
while True:
    now = rtc.datetime  # Read time from DS3231
    time_str = "{:02}:{:02}:{:02}".format(now.tm_hour, now.tm_min, now.tm_sec)
    time_label.text = time_str
    time.sleep(1)

```



##### 🧪 Key Concepts

- **The RTC stands alone**
  Thanks to its battery, the DS3231 keeps time even when the system is powered off.
- **It shares the I²C bus with the OLED**
  Multiple devices → one bus → unique addresses.
- **Reading the time**
  `rtc.datetime` returns a `time.struct_time` object.
- **Setting the time (run once!)**
  You only need to set the time when you first install the battery (or after replacing it).
  After that, the RTC keeps time for as long as the backup battery lasts. Remember to comment the line out again, otherwise the clock is reset every time the board restarts.
- **Temperature sensor**
  The DS3231 also has a built-in temperature sensor (accurate to about ±3°C), which it uses to compensate its own timekeeping:
  `rtc.temperature`
