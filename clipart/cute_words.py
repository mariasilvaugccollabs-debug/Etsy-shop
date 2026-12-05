"""Punny critter Valentine phrases, crayon lettering (600x300)."""
from cute_core import P, INK, text, heart, spark, line, mix

W_, H_ = 600, 300


def _fit(t, size, k, wmax=520):
    return round(min(size, wmax / (k * len(t.replace("&amp;", "&")))))


def two(l1, l2, c1, c2, s1=100, s2=110, deco=P["pink"]):
    def f():
        a, b = _fit(l1, s1, 0.6, 500), _fit(l2, s2, 0.53, 480)
        o = text(304, 124, l1, a, P["blush"], "Fredoka", 700) + text(300, 120, l1, a, c1, "Fredoka", 700)
        o += text(304, 244, l2, b, P["blush"], "Gochi Hand", 400) + text(300, 240, l2, b, c2, "Gochi Hand", 400)
        o += heart(60, 70, 1.5, deco, deg=-15) + heart(546, 232, 1.2, P["red"], deg=15) + spark(540, 70, 12) + spark(70, 240, 9, P["lilac"])
        return o, W_, H_
    return f


def one(txt, c, size=96, font="Fredoka", weight=700, deco=P["red"]):
    def f():
        k = 0.58 if font == "Fredoka" else 0.46
        sz = min(size, 520 / (k * len(txt)))
        o = text(304, 154 + sz * 0.33, txt, round(sz), P["blush"], font, weight) + text(300, 150 + sz * 0.33, txt, round(sz), c, font, weight)
        o += line([(150, 220), (300, 232), (450, 220)], deco, 4)
        return o + heart(510, 82, 1.4, deco, deg=15) + spark(80, 80, 12), W_, H_
    return f


WORDS = [
    ("some_bunny_loves_you", two("Some Bunny", "loves you", P["rose"], P["red"])),
    ("love_you_beary_much", two("Love you", "beary much", P["bear"], P["red"])),
    ("bear_hugs", one("Bear Hugs", P["bear"], 110)),
    ("youre_purrfect", two("You're", "purr-fect", P["fox"], P["rose"])),
    ("toadally_in_love", two("Toad-ally", "in love", P["leaf"], P["red"])),
    ("i_ruff_you", one("I Ruff You", P["bear"], 106)),
    ("youre_mice", two("You're", "so mice", "#8C8288", P["rose"])),
    ("hogs_and_kisses", two("Hogs", "&amp; kisses", P["rose"], P["red"])),
    ("ewe_are_loved", two("Ewe", "are loved", P["bear"], P["red"])),
    ("hedgehugs", one("Hedgehugs", P["brown"], 108)),
    ("owl_always_love_you", two("Owl always", "love you", P["brown"], P["rose"])),
    ("waddle_i_do_without_you", two("Waddle I do", "without you?", P["navy"], P["red"])),
    ("quackers_about_you", two("Quackers", "about you", P["fox"], P["rose"])),
    ("foxy_valentine", two("You're one", "foxy valentine", P["fox"], P["red"])),
    ("hoppy_valentines_day", two("Hoppy", "Valentine's Day", P["leaf"], P["red"])),
    ("happy_valentines_day", two("Happy", "Valentine's Day", P["rose"], P["red"])),
    ("be_mine", one("Be Mine", P["red"], 120, "Fredoka", 700, P["pink"])),
    ("xoxo", one("xoxo", P["rose"], 140, "Gochi Hand", 400)),
]
