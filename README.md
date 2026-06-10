# Tone-Controlled Bluetooth Audio Amplifier 🎵

## About the Project
This project involves the design and implementation of a custom tone-controlled audio amplifier. Developed as part of the EEE204 Electronics Laboratory, the system takes a wireless audio input via a Bluetooth module and allows real-time manual adjustment of bass, mid, treble, and overall volume.

## Hardware Components
The circuit was built and tested on both breadboards and perfboards. The main components include:
* **Bluetooth Audio Module:** For wireless signal transmission.
* **BC547 NPN Transistor:** Used in the pre-amplifier stage to boost the low-level audio signal.
* **Class D Amplifier Module:** Chosen for highly efficient power amplification to drive an 8Ω speaker.
* **Passive Components:** Various capacitors and resistors to form frequency-selective RC filters and block DC offsets.
* **Potentiometers:** For manual Bass, Mid, Treble, and Volume adjustments.

## System Architecture
1. **Pre-Amplification:** The weak signal from the Bluetooth receiver is amplified using the BC547 transistor.
2. **Tone Control Stage:** The signal passes through a network of RC filters configured as high-pass and low-pass filters. Potentiometers in this stage allow specific frequency band tuning.
3. **Power Amplification:** The shaped signal is fed into a Class D amplifier before reaching the speaker.

## Key Engineering Insights: Amplifier Class Comparison
During the design phase, a **Class A amplifier** was initially tested. However, it exhibited:
* High linearity but very low efficiency (20-30%).
* Significant heat generation and insufficient output power for the 8Ω speaker.

To resolve thermal and efficiency issues, the design was upgraded to a **Class D amplifier**. Operating as a switching amplifier, it provided:
* Extremely high efficiency (up to 90%+).
* Minimal heat dissipation and a much louder, clearer sound output, making it ideal for this wireless application.
