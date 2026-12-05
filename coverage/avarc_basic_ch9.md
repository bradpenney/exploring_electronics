# Coverage map: AVARC Basic course, Chapter 9 "Diodes, Transistors, Tubes"

Source: Annapolis Valley Amateur Radio Club online Basic course, Chapter 9
(199 slides incl. 36 review questions):
https://avarc.ca/wp-content/uploads/online-basic-course/Ch9-Diodes-Transistors-Tubes.pdf
(read 2026-12-05; slide numbers refer to that PDF).

Same rules as the other maps (full rule set in
`exploring_radio/coverage/README.md`). Electronics owns semiconductors, tubes,
and amplifiers as circuits; radio owns RF amplifier classes in transmitters
and linear amplifiers in the station (marked "radio").

## Status

| Slides | Chapter topic | Status | Where it lives |
|---|---|---|---|
| 3–13 | Atomic structure, valence electrons, bonds, conductors/insulators/semiconductors | ✅ | conductors_and_insulators.md |
| 14–21 | Doping; P-type and holes; N-type; current flow in each | ✅ | conductors_and_insulators.md, diodes_and_leds.md |
| 22–28 | PN junction, barrier potential, forward and reverse bias | ✅ | diodes_and_leds.md |
| 29–34 | Diode symbol, check-valve analogy, voltage drop (0.3 V Ge / 0.7 V Si), reverse ratings | ✅ | diodes_and_leds.md |
| 35–37 | Uses; half-wave rectifier, with a capacitor | ✅ | diodes_and_leds.md; full treatment planned in `power_supplies` (ch10 map) |
| 38–39 | AM demodulation (detector), AGC voltage | ✅ / radio | detection ✅ diodes_and_leds.md; AGC ✅ radio transmitters_and_receivers.md |
| 41–45 | Zener diodes, Zener shunt regulation | ◐ | Zener as a reference ✅ diodes_and_leds.md; the **Zener + series resistor shunt regulator** worked example goes into `power_supplies` |
| 46 | Varactor diode | ✅ | diodes_and_leds.md |
| 47–48 | LEDs | ✅ | diodes_and_leds.md |
| 51–56 | What transistors do; invention 1947, point-contact transistor | ◐ | function ✅ transistors.md; the 1947 history is a one-paragraph option (vacuum_tubes.md already mentions 1947) |
| 57–66 | BJT: NPN/PNP, layers, leads, current flow | ✅ | transistors.md |
| 67–79 | FETs: JFET, MOSFET, N/P channel, bias, pinch-off, pros and cons | ✅ | transistors.md |
| 80–83 | Amplifier efficiency and gain (voltage, current, power) | ◐ | gain and efficiency are defined in transistors.md's recap; a worked treatment goes in the new **`amplifiers`** article |
| 84–85 | Basic BJT and FET amplifier circuits, biasing | ◐ | transistors.md "Amplifying"; biasing in depth → `amplifiers` (common-emitter schematic) |
| 86–87 | **Push-pull (class B)** | ❌ | `amplifiers` (classes A, B, AB, C: conduction angle vs efficiency vs linearity; radio links it for why SSB needs a linear amplifier and FM/CW can use class C) |
| 88 | Feedback (negative stabilises, positive oscillates) | ✅ | transistors.md |
| 89–90 | Distortion; linear amplifier | ◐ | overdrive distortion ✅ transistors.md; clipping vs crossover distortion → `amplifiers` |
| 91–92 | Audio vs RF amplifiers | ❌ | `amplifiers` (bandwidth, tuned vs untuned loads; link radio resonance.md) |
| 93–95 | Transistor characteristics (ratings, gain-bandwidth) | ✅ | transistors.md "The Parts You'll Meet" |
| 96–101 | Integrated circuits, advantages | ◐ | ICs appear in package_types.md and the microcontroller topic; "why integrate" (matching, size, cost) is one paragraph for `amplifiers` (op-amps) or components.md |
| 102–123 | Vacuum tubes: Edison effect, diode, triode, grid bias, tetrode, pentode, pros and cons vs transistors | ✅ | vacuum_tubes.md |
| 124–125, 198–199 | Questions, next class | skip | |

## Review questions

B-004-001..005 (RQ 1–33, 35–36) all ✅ via radio start_here.md rows 15–17
(diodes_and_leds, transistors, vacuum_tubes). RQ 7 and 34 didn't match the
bank. The new `amplifiers` article adds depth, not missing exam topics.
