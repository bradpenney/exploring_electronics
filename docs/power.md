---
date: "2026-10-04 18:30"
title: "Power: Where a Circuit's Energy Comes From"
description: "The Power articles in reading order: cells and batteries, then voltage regulators, including how a power supply turns a wall outlet into steady DC."
---

# Power

Every circuit on this site needs a steady voltage from somewhere. This topic covers both ends of that: the chemistry that stores energy in a battery, and the regulators and supplies that turn a sagging battery or a wall outlet into the exact voltage a circuit wants. The wall-outlet side lives in [Voltage Regulators](voltage_regulators.md#putting-it-together-a-linear-power-supply), and the bench supply that powers projects has its own [tool page](tools/bench_power_supply.md).

The articles assume [Circuit Foundations](circuit_foundations.md), especially [Ohm's Law and Power](ohms_law.md); the regulators article also leans on [Diodes and LEDs](diodes_and_leds.md) and [Transistors](transistors.md).

<figure class="transit-map">
--8<-- "docs/images/landing/power.svg"
<figcaption>The reading order as one line. Every stop is a link.</figcaption>
</figure>

---

## 1. Storing It

Energy has to be stored somewhere before a portable circuit can use it.

- **[Cells and Batteries](batteries.md)** — how a cell pumps charge, why internal resistance steals voltage, eight chemistries compared, and how to charge and store them safely

## 2. Steadying It

A battery's voltage sags as it drains, and a wall outlet's alternates, so the next step is holding it steady.

- **[Voltage Regulators](voltage_regulators.md)** — linear regulators and their heat, dropout, switching regulators, and the four stages of a mains power supply

---

## Where to Start

Start with **[Cells and Batteries](batteries.md)**: every project here runs on one, and its sagging voltage is the reason regulators exist.
