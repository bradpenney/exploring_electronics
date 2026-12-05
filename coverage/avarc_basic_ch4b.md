# Coverage map: AVARC Basic course, Chapter 4B "Capacitance"

Source: Annapolis Valley Amateur Radio Club online Basic course, Chapter 4B
(77 slides incl. 12 review questions):
https://avarc.ca/wp-content/uploads/online-basic-course/Ch4B-Capacitance.pdf
(read 2026-12-05; slide numbers refer to that PDF).

Same rules as the chapter 2, 3, and 4A maps (and the full rule set in
`exploring_radio/coverage/README.md`): cover everything, in our own words,
from primary sources; never credit the course in prose. Electronics owns
capacitors as components; radio owns capacitive reactance and RF bypassing
(marked "radio").

## Status

| Slides | Chapter topic | Status | Where it lives |
|---|---|---|---|
| 3–6 | Review: inductance, reactance | ✅ | inductors.md; radio reactance_and_impedance.md |
| 7–9 | Capacitance; construction; blocks DC | ✅ | capacitors.md |
| 10–16 | Types: film/foil axial, electrolytic, radial, ceramic disc, variable, trimmer | ◐ | fixed types ✅ capacitors.md "Kinds of Capacitors"; **variable and trimmer capacitors** (air-variable in tuners, trimmers in RF stages) missing. Add a card |
| 17–18 | Marconi's capacitor at Glace Bay, Nova Scotia | ❌ | optional Canadian history hook for capacitors.md (verify: Glace Bay transatlantic station, 1902) |
| 19 | Symbols (fixed, polarized, variable) | ◐ | reading_schematics.md / capacitors.md; add the variable-capacitor symbol with the new card |
| 20–25 | Capacitors in DC and AC circuits; water-reservoir analogy | ✅ | capacitors.md (tanks figure, blocking DC/passing AC) |
| 26–30 | Coulomb, the farad, practical units | ✅ | capacitors.md, metric_prefixes.md |
| 31–32 | Factors affecting capacitance; dielectrics | ✅ | capacitors.md |
| 33–36 | Series and parallel combinations | ✅ | capacitors.md |
| 37 | **Working voltage** | ❌ | not on capacitors.md (checked 2026-12-05). Add: rated DC voltage, derating, why AC peak matters (ties to power_supplies filter caps) |
| 38 | Capacitor damage: arcing in variables, leaking/bulging electrolytics | ◐ | domed electrolytic ✅ (measuring section); arcing in a transmitting variable belongs with the working-voltage addition |
| 39 | **Surge voltage** rating | ❌ | add with working voltage (manufacturer datasheet definition) |
| 40–49 | Capacitive reactance X_C = 1/(2πfC), worked examples | radio ✅ | radio reactance_and_impedance.md |
| 42–43 | Energy storage and release | ✅ | capacitors.md "Energy: Half of Q × V" |
| 50 | RF bypass capacitor | radio ✅ | radio reactance_and_impedance.md |
| 51, 76–77 | Questions, next class | skip | |

## Review questions

B-005-001 (RQ 1–2) ✅ metric_prefixes.md; B-005-009 (RQ 3–8) ✅ capacitors.md
(via radio start_here.md row 12); B-005-010 (RQ 9–12) ✅ radio
reactance_and_impedance.md.
