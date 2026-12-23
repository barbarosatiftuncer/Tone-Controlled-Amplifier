# Tone-Controlled Bluetooth Amplifier

An audio amplifier with Bluetooth input and manual bass, mid, treble and volume controls, driving an 8 Ω speaker.

*EEE204 Electronics Laboratory project.*

## How it works

```mermaid
flowchart LR
    A[Bluetooth module] --> B[BC547 pre-amplifier]
    B --> C[RC tone control<br/>bass, mid, treble]
    C --> D[Class D amplifier]
    D --> E[8 Ω speaker]
```

1. **Pre-amplifier:** a BC547 transistor stage raises the weak signal from the Bluetooth module.
2. **Tone control:** RC filters split the signal by frequency, and potentiometers set the level of each band.
3. **Power stage:** a Class D module drives the speaker.

## Why Class D

The first version used a Class A output stage. It ran hot and could not deliver enough power to the speaker, so it was replaced.

| | Class A (first version) | Class D (final version) |
|---|---|---|
| Typical efficiency | 20–30 % | up to 90 % or more |
| Heat | High | Low |
| Result with the 8 Ω speaker | Not enough power | Louder and clearer |

## Hardware

- Bluetooth audio module
- BC547 NPN transistor
- Class D amplifier module
- 8 Ω speaker
- Potentiometers for bass, mid, treble and volume
- Resistors and capacitors for the filters and DC blocking

The circuit was tested on a breadboard and then built on perfboard.
