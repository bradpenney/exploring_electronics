# Coverage map: AVARC Basic course, Chapter 10 "Power Supplies"

Source: Annapolis Valley Amateur Radio Club online Basic course, Chapter 10
(137 slides incl. 20 review questions):
https://avarc.ca/wp-content/uploads/online-basic-course/Ch10-Power-Supplies.pdf
(read 2026-12-05; slide numbers refer to that PDF).

Same rules as the other maps (full rule set in
`exploring_radio/coverage/README.md`). Electronics owns how a power supply
works (new article **`power_supplies`**, Power topic, between batteries.md and
voltage_regulators.md) and mains hazards (new article **`mains_safety`**,
Brad 2026-12-05). Radio owns choosing and running a 13.8 V supply for a
transceiver (`powering_a_station`, marked "radio").

## Status

| Slides | Chapter topic | Status | Where it lives |
|---|---|---|---|
| 3–6 | Power requirements of amateur gear, 13.8 V, typical currents | radio ❌ | radio `powering_a_station` |
| 7–10 | Linear supply block diagram; mains and transformer | ✅ | voltage_regulators.md "Putting It Together" |
| 11–17 | Transformer turns ratio, worked examples | ✅ | magnetism.md |
| 18–26 | **Transformer power (VA) rating, worked sizing for a 20 A radio; exceeding the rating** | ◐ | VA rating ✅ magnetism.md; the sizing worked example (DC load → secondary VA, rectifier and form-factor losses) → `power_supplies` |
| 27–30 | Isolation, isolation transformer | ◐ | ✅ magnetism.md as a component; the safety reason → `mains_safety` |
| 31 | **Hot chassis ("widowmaker", transformerless AC/DC sets)** | ❌ | `mains_safety`; radio `shack_safety` links it (old tube gear at hamfests) |
| 33–35 | Rectification, half-wave | ✅ | diodes_and_leds.md |
| 36–41 | Full-wave centre-tap, bridge | ◐ | named in voltage_regulators.md / magnetism.md; step-by-step conduction per half-cycle with schematics → `power_supplies` |
| 42–43 | Diode considerations (PIV, surge current) | ◐ | PIV ✅ diodes_and_leds.md; PIV in each rectifier topology → `power_supplies` |
| 44 | Fuse placement | ✅ | open_short_fuses.md |
| 46–53 | Filtering: capacitor filter, output voltage (≈ peak), half- vs full-wave ripple, capacitor voltage rating, shortcomings | ◐ | ripple appears in voltage_regulators.md; the computed ripple (V = I ÷ f·C, 60 vs 120 Hz) → `power_supplies` (also needs capacitors.md working-voltage addition, ch4b map) |
| 54–55 | **Bleeder resistor** | ❌ | `power_supplies` (and the "charge outlasts the power" link from capacitors.md) |
| 56–57 | LC and pi filters, chokes | ❌ | `power_supplies` |
| 59–65 | Regulation; shunt regulators; Zener | ◐ | `power_supplies` (Zener shunt worked example); see ch9 map |
| 66–69, 71 | Series regulator, three-terminal regulators | ✅ | voltage_regulators.md |
| 70 | Crowbar protection | ✅ | voltage_regulators.md |
| 73–74 | The load; **chirp** from a poorly regulated supply | radio ◐ | chirp ✅ radio modulation.md; supply cause → radio `powering_a_station` |
| 75–76 | Monitoring output (meters on the supply) | radio ❌ | radio `powering_a_station` |
| 78 | Safety: fuse on the AC line, discharge capacitors | ✅ / ❌ | fuses ✅ open_short_fuses.md; discharge procedure → `mains_safety` / `power_supplies` safety section |
| 79–93 | Switch-mode supplies: advantages, transient filtering, voltage doubler, switching, transformers, optocouplers, **PWM** and PFM | ◐ | switching ✅ voltage_regulators.md "Switch It, Then Smooth It"; PWM by name, optocoupler isolation, and the mains-side voltage doubler are missing. Add PWM to voltage_regulators.md; optocoupler + doubler to `power_supplies` |
| 96, 137 | Questions | skip | |

## Review questions

B-003-008 (RQ 1–6) ✅ voltage_regulators.md (radio start_here row 18);
B-003-011 (RQ 19–20) ✅ radio; B-003-017 (RQ 7–12) ◐ supply theory here,
transceiver-specific parts → radio `powering_a_station`; B-004-002,
B-005-001/003/006 ✅.
