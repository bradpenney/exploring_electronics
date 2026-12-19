---
date: "2026-10-02 23:00"
title: "Circuit Foundations: Electricity from the Atom Up"
description: "The fourteen Circuit Foundations articles in reading order: charge, voltage, current, resistance, Ohm's law, AC, magnetism, capacitors, and inductors."
---

# Circuit Foundations

Every circuit is a push, a flow, and something in the way. This topic builds those three ideas from the atom up, then uses them on everything that follows: power and heat, faults and fuses, alternating current, magnetism, and the two components that store energy.

Each article stands on its own, but they're written to be read in this order, and each one ends by pointing to the next. No prior knowledge is assumed anywhere. If you're studying for the Canadian amateur radio Basic exam, [Start Here on Exploring Radio](https://radio.bradpenney.io/start_here/) shows which of these articles each exam topic draws on.

<figure class="transit-map">
--8<-- "docs/images/landing/circuit_foundations.svg"
<figcaption>The reading order as one line. Every stop is a link, and the numbers match the list below.</figcaption>
</figure>

---

## 1. What Electricity Is Made Of

The first three articles explain what moves in a circuit, and give the vocabulary every later article uses.

- **[Conductors, Insulators, and Semiconductors](conductors_and_insulators.md)** — why wires are copper, contacts are gold, and insulators are glass and plastic, from the atom up
- **[What Is Electricity?](what_is_electricity.md)** — the whole picture on one short page, before the deep dives
- **[Metric Prefixes and Units](metric_prefixes.md)** — milli, micro, kilo, and mega, until a reading of 0.025 A and one of 25 mA look like the same thing

## 2. The Three Quantities

Every circuit is described by three numbers, and each gets its own article.

- **[Voltage](voltage.md)** — energy per charge, always measured between two points
- **[Current](current.md)** — charge per second, the same all the way round a loop, and the quantity that hurts
- **[Resistance and Conductance](resistance.md)** — what sets a wire's resistance, how far a real resistor can stray from its marked value (its tolerance), and why a long extension cord gets warm

## 3. Putting Them to Work

With all three quantities defined, these articles connect them, and show what happens when a circuit fails.

- **[Ohm's Law and Power](ohms_law.md)** — the equation that ties the three together, the heat that follows, and where the law stops holding
- **[Open Circuits, Short Circuits, and Fuses](open_short_fuses.md)** — what happens when a circuit goes wrong, and the deliberate weak link that protects it

## 4. Beyond Steady DC

Everything so far has been steady current flowing one way; these two articles cover current that reverses, and the magnetism it brings with it.

- **[AC vs DC](ac_dc.md)** — current that reverses sixty times a second, the smooth sine-wave shape it follows, and what "120 V" really means
- **[Magnetism and Electromagnetism](magnetism.md)** — fields, electromagnets, induction, and transformers

## 5. Combining and Storing

The last four articles combine parts into real circuits, and introduce the two components that store energy.

- **[Series and Parallel Circuits](series_and_parallel.md)** — the two basic ways to wire parts together, and what each does to voltage and current
- **[Voltage Dividers](voltage_divider.md)** — two resistors that make any voltage you need, and why the output sags under load
- **[Capacitors](capacitors.md)** — storing charge, how fast a capacitor fills through a resistor (its time constant), and how a camera flash makes 15 kW from two AA cells
- **[Inductors](inductors.md)** — coils that resist change, and how a 12 V battery fires a spark plug at 40 kV

---

## What You'll Take Away

<div class="grid cards two-col" markdown>

-   **The vocabulary**

    ---

    Volts, amps, ohms, watts, farads, and henries, and the prefixes that scale them.

-   **The arithmetic**

    ---

    Ohm's law, power, series and parallel, and time constants, worked with real values.

-   **The judgement**

    ---

    How much current is safe, why a part gets hot, and what a fuse or a flyback diode (the diode that shields a switch from a coil's voltage spike) is for.

-   **The ground for everything else**

    ---

    Components, microcontrollers, and power all build on this topic.

</div>

---

## Where to Start

New to electronics? Start at the atom with **[Conductors, Insulators, and Semiconductors](conductors_and_insulators.md)**. If you'd rather see the whole picture first, **[What Is Electricity?](what_is_electricity.md)** covers it on one page and links into each deep dive.
