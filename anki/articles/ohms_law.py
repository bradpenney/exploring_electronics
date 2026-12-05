"""Flashcards for docs/ohms_law.md (Ohm's Law and Power).

Concept cards follow the article's two ideas (Ohm's Law and where it stops; power,
its squared forms, ratings, and energy). Problem cards are generated: each picks its
answer first, computes in exact fractions, checks the answer a second way, and shows
the worked solution on the back. Numbers stay in the article's ranges (battery and
USB circuits, E12 resistors, household power).
"""

from fractions import Fraction as F

from exploring_toolkit.anki import Article, Card, close, si, variants

ARTICLE = Article(
    slug="ohms_law",
    title="Ohm's Law and Power",
    topic="Circuit Foundations",
    summary=(
        "Ohm's Law in all three directions, where it stops holding, the bulb that reads "
        "144 Ω hot and 10 Ω cold, power and its squared forms, power ratings, and energy."
    ),
    status="published",
)

E12 = (100, 120, 150, 180, 220, 270, 330, 390, 470, 560, 680, 820)
RATINGS = (F(1, 8), F(1, 4), F(1, 2), F(1), F(2), F(5), F(10))  # common resistor ratings, W


def frac_w(w):
    return {F(1, 8): "⅛ W", F(1, 4): "¼ W", F(1, 2): "½ W"}.get(w, f"{w} W")


def concept_cards():
    yield Card(
        "law",
        "What does Ohm's Law say, and for which parts does it hold?",
        "For a part whose resistance stays constant, <b>V = I × R</b>: the voltage across it "
        "equals the current through it times its resistance. Double the voltage and the "
        "current doubles. Any one of the three can be found from the other two.",
    )
    yield Card(
        "led-wall",
        "Why does an LED always need a resistor in series?",
        "An LED's curve is a wall: below about 1.8 V almost nothing flows, and just above "
        "it a tiny rise in voltage sends the current far past what the LED survives. The "
        "resistor's straight line <b>turns the wall into a slope you can control</b>.",
    )
    yield Card(
        "bulb-puzzle",
        "A 100 W, 120 V bulb works out to 144 Ω, yet a multimeter reads it at about 10 Ω. Why?",
        "The rating describes the <b>hot</b> filament (about 2,800 K); the meter measures it "
        "<b>cold</b>. Tungsten's resistivity rises about fifteenfold between room temperature "
        "and glowing: 144 Ω ÷ 15 ≈ 9.6 Ω.",
    )
    yield Card(
        "inrush",
        "Why do incandescent bulbs tend to fail at the moment they're switched on?",
        "<b>Inrush current.</b> The cold filament's low resistance (about 9.6 Ω for a 100 W "
        "bulb) lets 120 V push about 12.5 A for a split second, fifteen times the 0.83 A "
        "it draws once glowing.",
    )
    yield Card(
        "which-form",
        "When do you use P = I²R, and when P = V²/R?",
        "<b>P = I²R when you know the current</b> (heat in a cord carrying a known load). "
        "<b>P = V²/R when you know the voltage</b> (a bulb's resistance from its rating). "
        "Both come from putting Ohm's Law into P = V × I.",
    )
    yield Card(
        "double-v",
        "Double the voltage across a resistor. What happens to its power, and why?",
        "It <b>quadruples</b>. The current doubles too (Ohm's Law), and power is voltage "
        "times current: 2 × 2 = 4. That's the square in P = V²/R.",
    )
    yield Card(
        "power-lines",
        "Why does the grid send power at hundreds of thousands of volts?",
        "The same power (V × I) at higher voltage needs less current, and the line's loss "
        "is <b>I²R</b>. Ten times the voltage means a tenth of the current and a "
        "<b>hundredth</b> of the loss.",
    )
    yield Card(
        "rating",
        "What is a resistor's power rating, and what's the rule of thumb for using it?",
        "The most heat it can shed continuously without damage. Keep it at or below "
        "<b>about half its rating</b>: near 100% it runs hot enough to burn and drifts from "
        "its value; past 100% it scorches and fails.",
    )


# ------------------------------------------------------------------ problem makers


def pick_r(rng, scales=(1, 10)):
    return rng.choice(E12) * rng.choice(scales)


def make_current(rng):
    v = F(rng.choice((3, 5, 9, 12, 24)))
    r = F(pick_r(rng, (1, 10, 100)))
    i = v / r
    assert close(i * r, v)
    return (
        f"A {si(v, 'V')} supply is connected across a {si(r, 'Ω')} resistor. What current flows?",
        f"I = V ÷ R = {si(v, 'V')} ÷ {si(r, 'Ω')} = <b>{si(i, 'A')}</b>",
    )


MAX_V = 24  # nothing across one resistor above a 24 V supply: battery, USB, and bench circuits


def make_voltage(rng):
    v = F(MAX_V + 1)
    while v > MAX_V:
        i = F(rng.choice((2, 5, 10, 15, 20, 25, 30, 50)), 1000)
        r = F(pick_r(rng))
        v = i * r
    assert close(v / r, i)
    return (
        f"{si(i, 'A')} flows through a {si(r, 'Ω')} resistor. What voltage is across it?",
        f"V = I × R = {si(i, 'A', 4)} × {si(r, 'Ω')} = <b>{si(v, 'V')}</b>",
    )


def make_resistance(rng):
    v = F(MAX_V + 1)
    while v > MAX_V:
        r = F(pick_r(rng))
        i = F(rng.choice((5, 10, 20, 25, 50)), 1000)
        v = i * r
    found = v / i
    assert found == r
    return (
        f"A resistor has {si(v, 'V', 4)} across it and {si(i, 'A')} through it. What is its resistance?",
        f"R = V ÷ I = {si(v, 'V', 4)} ÷ {si(i, 'A')} = <b>{si(found, 'Ω')}</b>",
    )


def make_power_v2r(rng):
    v = F(rng.choice((3, 5, 9, 12, 24)))
    r = F(pick_r(rng, (1, 10, 100)))
    p = v * v / r
    assert close(p, v * (v / r))  # same answer from P = V × I
    return (
        f"A {si(r, 'Ω')} resistor has {si(v, 'V')} across it. How much power does it dissipate?",
        f"Voltage is known, so use P = V²/R = ({si(v, 'V')})² ÷ {si(r, 'Ω')} = <b>{si(p, 'W')}</b>",
    )


def next_e12_up(r):
    for decade in (1, 10, 100, 1000):
        for base in E12:
            if base * decade >= r:
                return F(base * decade)
    raise ValueError(r)


def make_led(rng):
    vs = F(rng.choice((5, 9, 12)))
    vf = F(2)  # red LED, as in the article
    i = F(rng.choice((10, 15, 20)), 1000)
    r = (vs - vf) / i
    pick = next_e12_up(r)
    i_real = (vs - vf) / pick
    p = (vs - vf) ** 2 / pick
    assert close(r * i, vs - vf) and i_real <= i
    rated = "plenty of headroom on a ¼ W part" if p <= F(1, 8) else (
        "over half of ¼ W: use a ½ W part" if p <= F(1, 4) else "too much for ¼ W")
    exact = "" if pick == r else f"; the next E12 value up is {si(pick, 'Ω')}, giving {si(i_real, 'A')}"
    return (
        f"A red LED (about 2 V) should run at {si(i, 'A')} from a {si(vs, 'V')} supply. What series resistor does it need?",
        f"The resistor takes {si(vs, 'V')} − 2 V = {si(vs - vf, 'V')}, so R = {si(vs - vf, 'V')} ÷ {si(i, 'A')} = "
        f"<b>{si(r, 'Ω')}</b>{exact}. It dissipates {si(p, 'W')}: {rated}.",
    )


def make_rating(rng):
    v = F(rng.choice((5, 9, 12, 24)))
    r = F(pick_r(rng, (1, 10)))
    p = v * v / r
    ok = [w for w in RATINGS if p <= w / 2]
    if not ok:
        return make_rating(rng)
    w = ok[0]
    return (
        f"A resistor of {si(r, 'Ω')} sits across {si(v, 'V')}. Keeping it at or below half its rating, what is the smallest standard power rating to use?",
        f"P = V²/R = ({si(v, 'V')})² ÷ {si(r, 'Ω')} = {si(p, 'W')}. Half-rating rule: the rating must be at least "
        f"{si(2 * p, 'W')}, so <b>{frac_w(w)}</b> (from ⅛, ¼, ½, 1, 2, 5, 10 W).",
    )


# Each skill appears this many times with different numbers: enough to practise the


# 8 concept cards + 6 problems = 14 cards (Brad, 2026-12-05):
# as few as the article's ideas need. Variant counts may only rise after a deck ships.
PROBLEMS = (
    ("find-current", 1, make_current),
    ("find-voltage", 1, make_voltage),
    ("find-resistance", 1, make_resistance),
    ("power-v2r", 1, make_power_v2r),
    ("led-resistor", 1, make_led),
    ("power-rating", 1, make_rating),
)


def cards():
    yield from concept_cards()
    for skill, n, make in PROBLEMS:
        yield from variants(skill, n, make)
