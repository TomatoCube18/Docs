## 🐻 Bear-Buddy D.I.Y Desktop Companion - Quick Start Guide (ESP32-C3 & RP2040)



Last Updated: 18th Dec 2026

Welcome to Bear-Buddy! This guide takes you from a box of parts and electronic components to a working, programmable desktop gizmo. You will solder and assemble it, check it, load firmware onto it, and then move on to your first program to give Bear-Buddy a purpose (its behaviour and functionality).

Bear-Buddy comes in **two versions**, each with a different "brain" board: the **ESP32-C3** version and the **RP2040** version. Soldering, assembly and checking are the same for both. Loading firmware, the programming guides and the pin numbers are different, so each of those sections has a part for each version.

---

## Contents

1. [Why Bear-Buddy?](#1-why-bear-buddy)
2. [What You Need](#2-what-you-need)
3. [Soldering Basics](#3-soldering-basics)
4. [Assembling Bear-Buddy](#4-assembling-bear-buddy)
5. [Checking Your Board](#5-checking-your-board)
6. [Loading Firmware](#6-loading-firmware)
7. [Next Steps](#7-next-steps)
8. [Troubleshooting](#8-troubleshooting)

---

## 1. Why Bear-Buddy?

We created Bear-Buddy to be more than a DIY electronics kit - it is a learning path. One board carries you through the core skills of electronics, and on to programming embedded microcontrollers (MCUs), one step at a time.

### Hands-on skills

| Skill | What you learn |
|---|---|
| **Soldering** | Handling a soldering iron safely, making clean and reliable joints, reading component markings and polarity |
| **Troubleshooting** | Inspecting joints, using a multimeter, finding shorts and open circuits, thinking like an engineer when something does not work |
| **Assembly (soldering) planning** | Why the order you solder the parts in matters, and how to read a PCB silkscreen |

### A coding pathway that grows with you

Both versions of Bear-Buddy support every stage of your coding journey:

```
 MicroBlocks   ──►   CircuitPython              ──►   Arduino / C / C++
 (blocks)            (text, Python interpreter)       (true embedded systems)
```

1. **MicroBlocks - start here.** Drag-and-drop blocks that run live on the board. Change a block and see the result instantly - no compiling, no waiting. Perfect for anyone new to logic, loops, events and reading sensor data.
2. **CircuitPython - graduate to typed code.** Real Python code, saved as a file on the board. You learn syntax, libraries, functions and debugging, in a language widely used in industry, research and A.I.
3. **C / C++ - go advanced.** Using tools like the Arduino IDE, you work closer to the hardware: memory, timing, peripherals and performance. This is the language of professional embedded systems.

Because the hardware stays the same, you never have to start over - you simply load new firmware onto the board when you are ready for the next level.

### Two versions, one bear

| | ESP32-C3 Bear-Buddy | RP2040 Bear-Buddy |
|---|---|---|
| **Brain board** | ESP32-C3 SuperMini | RP2040-Zero |
| **Processor** | Espressif ESP32-C3, 32-bit RISC-V, up to 160 MHz | Raspberry Pi RP2040, dual-core 32-bit Arm Cortex-M0+, up to 133 MHz |
| **Wireless** | Wi-Fi and Bluetooth LE (ready for IoT projects) | None |
| **Loading firmware** | Web loader in Chrome / Edge | Drag-and-drop a `.uf2` file onto a USB drive |
| **CircuitPython files** | Uploaded through Thonny | Copied onto a `CIRCUITPY` USB drive |
| **Bootloader button** | BOOT on the SuperMini, *or* Bear-Buddy's Button A | BOOT on the RP2040-Zero only |
| **Extra on the brain board** | A small blue LED (`IO8`) | An RGB NeoPixel LED (`GP16`) |

> 💡 **Which version do I have?** Look at the small "brain" board soldered onto the bear: its name, **ESP32-C3 SuperMini** or **RP2040-Zero**, is printed on it.

---

## 2. What You Need

### In the kit

- Bear-Buddy production PCB
- The brain board: an **ESP32-C3 SuperMini** *or* an **RP2040-Zero** module, depending on your version
- 3D printed parts, laser-cut acrylic, and an assortment of screws, nuts and stand-offs
- 5x5 NeoPixel matrix module (with ribbon cable)
- Through-hole components (resistors, capacitors, LED, tactile switches, connectors, etc.)
- One surface-mount component - the AMS1117 LDO voltage regulator

> Check your parts against the kit's parts list before you start.

### Tools

| Tool | Notes |
|---|---|
| Soldering iron | Temperature-controlled, 40-60 W recommended |
| Solder wire | 0.6-0.8 mm rosin-core wire |
| Soldering iron stand + tip cleaner | Brass wool or a damp sponge |
| Flush/side cutters | For trimming component legs |
| Desoldering wick or pump | For fixing mistakes |
| Multimeter | For checking your board |
| Safety glasses (recommended) | Clipped leads and solder can fly |
| Fume extraction or good ventilation | Do not breathe in the flux smoke |
| USB-C **data** cable | For connecting to your computer |
| A computer | **ESP32-C3:** with Google Chrome or Microsoft Edge, for the web firmware loader. **RP2040:** any Windows, macOS or Linux computer. |

---

## 3. Soldering Basics

### 3.1 Safety first

- The tip of a soldering iron is around **350 °C**. Always return it to its stand - never lay it on the bench.
- Wear **safety glasses**, especially when trimming leads.
- Work in a **well-ventilated** area or use a fume extractor.
- **Wash your hands** after soldering, and do not eat or drink at your workbench while you are soldering.
- Switch the iron **off** when you take a break or finish.

### 3.2 Setting the temperature

| Solder type | Typical alloy | Recommended iron temperature |
|---|---|---|
| Leaded | 60/40 or 63/37 (tin/lead) | **320 - 350 °C** |
| Lead-free | SAC305 / Sn99.3Cu0.7 | **350 - 380 °C** |

Tips:

- Start at the lower end and increase only if the solder is slow to melt.
- Larger pads and ground connections (connected to big copper areas) soak up heat - they may need a few seconds longer, or 10-20 °C more.
- Too hot burns the flux, oxidises the tip and can lift pads off the PCB. Too cold gives dull, lumpy "cold" joints.

### 3.3 Prepare your tip

1. Let the iron reach temperature.
2. Wipe the tip on brass wool or a damp sponge.
3. **Tin the tip** - melt a small amount of fresh solder onto it so it is shiny. A tinned tip transfers heat much better.
4. Re-tin regularly while working, and before returning the iron to its stand.

### 3.4 Soldering a through-hole joint

![3.5.0 - Soldering-steps](assets/3.5.0%20-%20Soldering-steps.png)

1. **Insert** the component leg through the hole, from the silkscreen side. Bend the legs slightly outward on the other side so the part stays in place.
2. **Heat** - touch the tip so it contacts **both** the pad and the leg at the same time. Hold for about 1-2 seconds.
3. **Feed/add solder** into the joint (the pad and leg, not the iron tip). It should flow around the leg and fill the hole.
4. **Remove the solder** first, then **remove the iron**. The whole joint takes about 3-5 seconds.
5. **Hold still** while the solder cools - do not move the part for a couple of seconds.
6. **Trim** the excess leg just above the joint with flush cutters. Point the leg away from your face (and others!) when cutting.

### 3.5 What a good joint looks like

![3.5.1 - Soldering-Defects](assets/3.5.1%20-%20Soldering-Defects.png)

| Joint | What you see | Fix |
|---|---|---|
| **Good** | Shiny, smooth, cone/volcano shape, pad fully covered | Nothing - well done! |
| **Not enough solder** | Pad or hole not fully covered | Reheat and add a little more solder |
| **Too much solder** | A round ball sitting on the pad | Reheat and remove the excess with wick |
| **Cold joint** | Dull, grainy or cracked | Reheat until it flows, add a touch of fresh solder |
| **Short / solder bridge** | Solder joining two neighbouring pads | Drag the iron between the pads, or use desoldering wick |
| **Too much heat** | Dry (not shiny) and might chip off when touched | Once the joint has cooled, remove the solder with wick or a pump, and solder it again |

### 3.6 General assembly tips

- **Low to tall** - solder the shortest parts first (resistors), then taller parts (switches, connectors, the brain board). The board will lie flat on the bench while you work.
- **Check polarity** before soldering LEDs, electrolytic capacitors, the regulator and connectors. Desoldering a multi-pin part is much harder than placing it correctly.
- **Tack one pin first** on multi-pin parts. Check the part is flat and straight, then solder the rest.
- **Inspect as you go** - do not wait until the end to look for problems.

---

## 4. Assembling Bear-Buddy

### 4.1 Follow the instructor (us) or the animated assembly guide

If you are working through this on your own, the step-by-step animated assembly guide shows exactly where each part goes, in the recommended order. You can play it, step through it one part at a time, and change the playback speed:

**👉 [Bear-Buddy v1.2 Animated Assembly Guide](https://tomatocube.com/file_dir/workshop_BearBuddy/Files_v1/Misc/AssemblyGuide/)**

Keep it open beside your workbench and work through the steps in order.

### 4.2 Bear-Buddy specific notes

- **Order matters for the AMS1117 regulator.** Solder the AMS1117 *before* the I²C Grove connector, so you do not scorch the connector's plastic with the iron.
- **Some parts go on the bottom face.** The tactile switches and the NeoPixel matrix connection mount on the **bottom side** of the board - double check their placement before soldering them.
- **The NeoPixel matrix ribbon cable is soldered directly** into the board (not plugged into a header). Take care to match the wires to the correct pads.
- **The nose LED is bent 90° twice** so its dome shines through the hole to the bottom face. Bend it to shape before soldering, and check its polarity (the longer leg is **+**).

---

## 5. Checking Your Board

Before you plug anything in, spend five minutes checking your work. It can save your board (and your computer's USB port).

### 5.1 Visual inspection

- [ ] Every joint is shiny and cone-shaped
- [ ] No solder bridges between neighbouring pads
- [ ] No missed joints (look at every pad!)
- [ ] All leads trimmed, no loose clippings stuck on the board
- [ ] LEDs, capacitors, regulator and connectors fitted the right way round

### 5.2 Multimeter checks (power OFF)

Set your multimeter to **continuity** (beep) or **resistance** mode:

| Test | Expected result |
|---|---|
| **5V** to **GND** | No beep (no short) |
| **3V3** to **GND** | No beep (no short) |
| **5V** to **3V3** | No beep (no short) |

If any test beeps, **do not plug the board in**. Look for a solder bridge or a part fitted the wrong way.

### 5.3 First power-up

1. Plug Bear-Buddy into your computer with a USB-C data cable.
2. Watch and sniff: nothing should get hot, smell, or let out the magical white smoke. If it does, unplug immediately.
3. Optionally, measure the **3V3** pin to **GND** - you should read about **3.3 V**.

---

## 6. Loading Firmware

Bear-Buddy can run different firmware depending on which language you want to use: **MicroBlocks** or **CircuitPython**. How you load it depends on your version:

- **ESP32-C3 Bear-Buddy:** go to [§6.1](#61-esp32-c3-bear-buddy-the-c3-web-loader)
- **RP2040 Bear-Buddy:** go to [§6.2](#62-rp2040-bear-buddy-drag-and-drop-uf2)

### 6.1 ESP32-C3 Bear-Buddy: the C3 Web Loader

You load the firmware straight from your web browser - nothing to download or install.

#### Requirements

- **Google Chrome** or **Microsoft Edge** on a desktop or laptop (the loader uses Web Serial, which these browsers support)
- A USB-C **data** cable (many cables bundled with power banks only charge)
- Close any other program using the board: the MicroBlocks IDE, Thonny, Arduino IDE or a serial monitor

#### Step 1: Put the ESP32-C3 into bootloader mode

To load new firmware, the ESP32-C3 must be in its **bootloader (download) mode**. On the ESP32-C3 Bear-Buddy, **Button A is wired to the SuperMini's BOOT button**, so you can press either one. Use either method:

**Method 1 - Hold while plugging in**
1. Unplug Bear-Buddy.
2. **Press and hold the BOOT button** on the ESP32-C3 SuperMini (or **Button A** on Bear-Buddy).
3. Plug in the USB cable.
4. Release the button.

**Method 2 - Using the Reset button** (board already plugged in)
1. **Press and hold the BOOT button** on the ESP32-C3 SuperMini (or **Button A** on Bear-Buddy).
2. **Tap the RESET button** on the SuperMini once.
3. Release the BOOT button (or Button A).

The board is now waiting for new firmware. (Nothing will light up - that is normal.)

#### Step 2: Flash with the C3 Web Loader

Open the loader:

**👉 [TomatoCube ESP32-C3 Firmware Updater](https://tomatocube.com/file_dir/misc_files/ESP32-C3_Flasher/)**

1. **Which board do you have?** - choose the **5x5 NeoPixel matrix** version (Bear-Buddy).
2. **What should it run?** - choose your firmware:
   - **MicroBlocks** - if you are starting out with block coding
   - **CircuitPython** - if you are ready to write Python code
3. **Flash it**
   - Tick **Erase everything first** when switching between firmware types. *Note: this deletes any programs and files saved on the board.*
   - Press **Flash firmware**.
   - Select your board's serial port in the pop-up and click **Connect**.
4. Wait for the progress bar to reach **100%**.
5. Press the **RESET** button (or unplug and replug) to start the new firmware.

> **Tip:** You can come back to this loader at any time to switch Bear-Buddy between MicroBlocks and CircuitPython.

### 6.2 RP2040 Bear-Buddy: drag-and-drop UF2

The RP2040 has a **drag-and-drop bootloader** built into the chip: it shows up on your computer as a USB drive, and you install firmware by copying a `.uf2` file onto it. No special software or browser is needed.

#### Step 1: Download the firmware you want

| Firmware | Where to get the `.uf2` file |
|---|---|
| **MicroBlocks** | The **TomatoCube RP2040 Firmware File** from the [RP2040_Microblocks firmware Repo](assets/RP2040_Firmware/TomatoCube%20MicroBlocks%20VM%20Firmware%20on%20RP2040.md) |
| **CircuitPython** | The **RP2040-Zero** firmware from https://circuitpython.org/downloads (search *RP2040-Zero*) |

> 💡 Note:
> For MicroBlocks, always use the **TomatoCube** build: it already knows where Bear-Buddy's LED, buttons, I²C bus and NeoPixel matrix are.

#### Step 2: Put the RP2040 into bootloader mode

On the RP2040 Bear-Buddy, use the **BOOT button on the RP2040-Zero** itself. (Unlike the ESP32-C3 version, Button A is an ordinary button here.)

1. **Press and hold the BOOT button** on the RP2040-Zero.
2. While still holding it, plug in the USB cable (or, if it's already plugged in, **tap the RESET button** on the RP2040-Zero).
3. Release **BOOT**.
4. A USB drive called **`RPI-RP2`** appears on your computer (it contains `INDEX.HTM` and `INFO_UF2.TXT`).

#### Step 3: Drag the firmware onto the drive

1. Drag the `.uf2` file you downloaded onto the **`RPI-RP2`** drive.
2. Wait for the copy to finish. The `RPI-RP2` drive disappears and the board restarts by itself with the new firmware. (If it doesn't, tap **RESET**.)
3. Your computer may say the drive was "not ejected properly". That's normal, because the board disconnects the drive itself.

With **CircuitPython**, Bear-Buddy then shows up as a new USB drive called **`CIRCUITPY`**. That's where your code and libraries live. With **MicroBlocks**, no drive appears; open the MicroBlocks IDE and connect.

> **Tip:** To switch between MicroBlocks and CircuitPython at any time, just repeat Steps 2 and 3 with the other `.uf2` file.

---

## 7. Next Steps

Now pick the guide that matches your Bear-Buddy version and the firmware you loaded:

| | ESP32-C3 Bear-Buddy | RP2040 Bear-Buddy |
|---|---|---|
| 🧩 **MicroBlocks** | **[MicroBlocks Mini-Camp (ESP32-C3)](Bear-Buddy_ESP32-C3_MicroBlocks_Mini-Camp.md)** | **[MicroBlocks Mini-Camp (RP2040)](Bear-Buddy_Pico_MicroBlocks_Mini-Camp.md)** |
| 🐍 **CircuitPython** | **[CircuitPython Mini-Camp (ESP32-C3)](Bear-Buddy_ESP32-C3_CircuitPython_Mini-Camp.md)** | **[CircuitPython Mini-Camp (RP2040)](Bear-Buddy_Pico_CircuitPython_Mini-Camp.md)** |

- **MicroBlocks:** connect to the MicroBlocks IDE, blink the LED, light up the 5x5 NeoPixel matrix and react to button presses - all with blocks.
- **CircuitPython:** set up your code editor, write your first `code.py`, and control the LED, buttons and NeoPixel matrix with Python.

### ⚙️ Going further: C / C++

When you are comfortable with CircuitPython, you can program Bear-Buddy in C/C++:

- **ESP32-C3:** the Arduino IDE (with the ESP32 board package) or Espressif's ESP-IDF.
- **RP2040:** the Arduino IDE (with an RP2040 board package such as *Raspberry Pi Pico/RP2040* by Earle Philhower) or the Raspberry Pi Pico SDK.

Uploading a C/C++ program replaces the current firmware. You can always go back to MicroBlocks or CircuitPython: with the web loader (ESP32-C3), or by dragging the `.uf2` file onto the board again (RP2040).

Everything on Bear-Buddy is already wired to a fixed pin on the brain board. When programming in C/C++, you just address the right pin in your code. Here is the full map for both versions:

| Peripheral | ESP32-C3 Pin(s) | RP2040 Pin(s) |
| --- | --- | --- |
| **Simple LED** (nose) | `IO3` | `GP29` |
| **Button A** | `IO9` (also BOOT / strapping pin) | `GP28` |
| **Button B** | `IO4` | `GP8` |
| **Buzzer** | `IO10` | `GP3` |
| **NeoPixel 5×5 Matrix** (serpentine) | `IO7` | `GP6` |
| **IR Receiver** | `IO21` | `GP15` |
| **I²C bus** | `SDA = IO5`, `SCL = IO6` | `SDA = GP4`, `SCL = GP5` |
| **On the brain board** | Blue LED on `IO8` (active-low) | Onboard NeoPixel on `GP16` (on the RP2040-Zero) |

**ESP32-C3 Bear-Buddy:**

![1.3.1 - BearBuddy_Pinout](assets/1.3.1%20-%20BearBuddy_Pinout.png)

**RP2040 Bear-Buddy:**

![1.3.1 - BearBuddy_Pico_Pinout](assets/1.3.1%20-%20BearBuddy_Pico_Pinout.png)

> 💡 Note:
> Keep this table handy! It's the only information you truly need when moving on to advanced C/C++ programming.

---

## 8. Troubleshooting

### Both versions

| Problem | Things to try |
|---|---|
| **Board gets hot or nothing works after plugging in** | Unplug immediately. Re-check for solder bridges and component polarity (Section 5). Check the AMS1117 orientation. |
| **Some NeoPixels do not light** | Re-check the ribbon cable solder joints and wire order on the matrix connection. |
| **Button does nothing** | Re-check the tactile switch joints on the bottom face. |
| **Nose LED does not light** | Check its polarity (long leg = +) and its solder joints. |
| **Port is busy / access denied** | Close the MicroBlocks IDE, Thonny, Arduino IDE, serial monitors or other browser tabs using the board. |

### ESP32-C3 Bear-Buddy

| Problem | Things to try |
|---|---|
| **No serial port appears in the loader** | Use a USB **data** cable. Unplug, wait 3 seconds, plug back in. On Windows, try a different USB socket. |
| **"Failed to connect" when flashing** | Put the board into bootloader mode by hand (Section 6.1, Step 1), then press Flash again and choose the port. |
| **Still stuck after flashing** | In the loader, open **Technical log** and use **Copy log** - share it with your instructor. |

### RP2040 Bear-Buddy

| Problem | Things to try |
|---|---|
| **The `RPI-RP2` drive doesn't appear** | Use a USB **data** cable. Make sure you hold the **BOOT button on the RP2040-Zero** (not Button A) *before* plugging in or tapping RESET, and keep holding it for a moment. Try a different USB socket. |
| **Nothing happens after copying the `.uf2`** | Check you downloaded the firmware for the **RP2040-Zero** (an RP2350 / Pico 2 file won't run). Tap RESET, or unplug and replug. |
| **The `CIRCUITPY` drive doesn't appear after installing CircuitPython** | Wait a few seconds, then tap RESET. If it still doesn't appear, put the board back into bootloader mode and copy the CircuitPython `.uf2` again. |

---

*Bear-Buddy Quick Start Guide - TomatoCube. Happy making!* 🐻
