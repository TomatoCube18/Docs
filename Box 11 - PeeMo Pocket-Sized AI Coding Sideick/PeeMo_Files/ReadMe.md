PeeMo CircuitPython Firmware – v11.0.0

Welcome to the PeeMo CircuitPython Firmware v11.0.0 release by TomatoCube!

This directory contains firmware, demo files, and supporting libraries for PeeMo, along with firmware builds for other compatible Raspberry Pi Pico-based devices.

1. Recommended Hardware – Raspberry Pi Pico 2 Series

For the best experience, we recommend using either the Raspberry Pi Pico 2W or Raspberry Pi Pico 2.

These boards offer the recommended hardware configuration for PeeMo v11.0.0.

Hardware

Firmware

Raspberry Pi Pico 2W

TomatoCube_PeeMo_Pico2W_firmware_v11.0.0.uf2

Raspberry Pi Pico 2

TomatoCube_PeeMo_Pico2_firmware_v11.0.0.uf2

Demo Files (Shared)

Both Pico 2W and Pico 2 use the same demo package:

TomatoCube_PeeMo_Pico2W_Demo.zip

The demo ZIP contains the example projects and supporting files, including the patched picogame_audioout.py library in its lib folder.

2. Additional Libraries

The following library packages are required to support the PeeMo v11.0.0 environment.

Library

Download

PicoGame Library

picogame-libs-11.x-mpy-0.3.7.zip

Adafruit CircuitPython Bundle

adafruit-circuitpython-bundle-11.x-mpy-20261216.zip

Optional: Patched Audio Output Library

picogame_audioout.py

A patched version is already included in the Demo ZIP under its lib folder. You generally do not need to download or install it separately unless you intend to replace or update the library manually.

3. Experimental Hardware – Original Raspberry Pi Pico / Pico W

<small>Experimental release – Not the recommended hardware configuration.</small>

We have also included firmware builds for the original Raspberry Pi Pico and Pico W, powered by the RP2040 MCU.

While most of the PeeMo code should work on these boards, there are two potential limitations to consider:

Onboard Flash Memory: The original boards have less onboard flash memory, which may limit available storage and the number of demo files that can be accommodated.

Display Performance: Screen performance may be slower compared to the newer Pico 2 series.

These builds are provided for experimentation and compatibility testing.

Hardware

Firmware

Demo Files

Raspberry Pi Pico (RP2040)

Firmware

Demo ZIP

Raspberry Pi Pico W (RP2040)

Firmware

Demo ZIP

4. MakeCode Arcade Console – RP2040 Edition

This release also includes a dedicated firmware build for the TomatoCube MakeCode Arcade Console (RP2040 Edition).

Unlike PeeMo, this version is designed for the MakeCode Arcade Console, which uses the RP2040 MCU and a smaller, lower-resolution LCD display.

All demo graphics and assets have been rescaled to accommodate the console's display resolution.

Component

Download

Firmware

TomatoCube_MakeCodeArcade_RP2040_firmware_v11.0.0.uf2

Demo Files

TomatoCube_MakeCodeArcade_RP2040_Demo.zip

5. Quick Download Reference

For convenience, here is a quick reference to the recommended downloads.

For PeeMo (Pico 2W / Pico 2):

Select the appropriate firmware for your board.

Download the shared Pico 2W Demo ZIP.

Download the required PicoGame and CircuitPython library bundles.

For experimental original Pico / Pico W builds:

Select the firmware corresponding to your board.

Download its matching Demo ZIP.

For MakeCode Arcade Console (RP2040):

Download the MakeCode Arcade Console firmware.

Download the matching MakeCode Arcade Demo ZIP.

Notes

Always select the firmware that matches your hardware.

The Pico 2W and Pico 2 share the same demo package.

The original Pico and Pico W experimental builds have their own respective demo packages.

The MakeCode Arcade Console firmware and demos are specifically adapted for its smaller display.

Please refer to the corresponding project documentation for firmware installation and setup instructions.

Happy Making!

TomatoCube – Designed & Made in Malaysia 🇲🇾
