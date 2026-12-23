# Tone-Controlled Bluetooth Amplifier

An audio amplifier with Bluetooth input and manual bass, mid, treble and volume controls, driving an 8 Ω speaker. A four-LED VU meter shows the signal level.

*EEE204 Electronics Laboratory project, Izmir Katip Celebi University, July 2025.*

| Component side | Solder side | Breadboard prototype |
|:---:|:---:|:---:|
| ![Perfboard, component side](docs/images/perfboard-front.jpg) | ![Perfboard, solder side with the Bluetooth and Class D modules](docs/images/perfboard-back.jpg) | ![Breadboard prototype](docs/images/breadboard.jpg) |

## How it works

```mermaid
flowchart LR
    A[Bluetooth module] --> B[Volume]
    B --> C[BC547 pre-amplifier]
    C --> D[RC tone control<br/>bass, mid, treble]
    D --> E[PAM8403<br/>Class D amplifier]
    E --> F[8 Ω speaker]
```

1. **Volume:** a 50 kΩ potentiometer sets the level of the Bluetooth signal.
2. **Pre-amplifier:** a BC547 common-emitter stage amplifies the signal and makes up for the loss in the passive filters. At 12 V it is biased at about 0.44 mA with 5.4 V on the collector (calculated for β = 100).
3. **Tone control:** three RC networks, each with a 100 kΩ potentiometer, adjust one part of the audio band.
4. **Power stage:** a PAM8403 Class D module, running from 5 V, drives the speaker.
5. **VU meter:** four LEDs light up with the signal level.

## Schematic

Pre-amplifier and tone control, drawn in Proteus. The PAM8403 module and the VU meter are not included.

![Proteus schematic of the pre-amplifier and tone control](docs/images/schematic.jpg)

| Section | Parts |
|---|---|
| Volume and input coupling | RV1 50 kΩ, C3 100 nF |
| Pre-amplifier | Q2 BC547, R6 1 MΩ, R7 15 kΩ, R8 680 Ω, C4 4.7 µF |
| Bass | RV4 100 kΩ, C7 470 nF, C8 330 nF, R10 4.7 kΩ, R11 10 kΩ, R9 5.6 kΩ |
| Mid | RV3 100 kΩ, C6 100 nF, C9 47 nF, R12 and R13 2.2 kΩ |
| Treble | RV2 100 kΩ, C5 4.7 nF, C10 470 nF |

In the drawing, R6 is labelled `1m` and C7 `473nF`. The actual parts are 1 MΩ and 470 nF.

## Calculated frequency response

![Calculated gain against frequency for the bass, mid and treble controls](docs/images/frequency-response.png)

Each panel moves one control while the other two stay at centre. The curves are calculated from the schematic values, not measured. They assume maximum volume and leave out the loading of the PAM8403 module.

- **Bass** acts mainly below 100 Hz, with a range of about 10 dB at 20 Hz.
- **Mid** has its largest range, about 13 dB, near 300 Hz.
- **Treble** boosts by about 6 dB at 10 kHz. At full cut it also removes most of the mid-range, because C10 is large (470 nF).

To reproduce the plot, run `python analysis/frequency_response.py` (needs NumPy and Matplotlib).

## Why Class D

The first version used a Class A output stage. The sound was clear, but the transistor heated up quickly and the output was too weak for the 8 Ω speaker, so it was replaced.

| | Class A (first version) | Class D (final version) |
|---|---|---|
| Typical efficiency | 20–30 % | up to 90 % or more |
| Heat | High | Low |
| Sound with the 8 Ω speaker | Clear but weak | Clear and loud |

## Results

- The bass, mid, treble and volume controls all worked in real time.
- The BC547 stage gave enough gain to drive the tone control.
- The PAM8403 module played loud and clear with very little heat.

## Repository structure

```
analysis/
└── frequency_response.py   Bias point and frequency response from the schematic
docs/images/                Photos, schematic and plot used in this README
```

## Team

Barbaros Atıf Tunçer, Yahya Orçun Bilsel, Kemal Karabaş, Zeynep Nurefşan Akkoç, Zeynep Öztürk
