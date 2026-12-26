import os

ENTRY = """Proof Before Print. Sold to: Independent cafes and bakeries changing their menu. Price: $9 per menu, up to 60 items.
The page: Proof Before Print / Your menu, proofread before it prints. / For independent cafes and bakeries changing their menu. / $9 per menu, up to 60 items / Before Capuccino…
The Visitor, 74 out of 100: A worked menu, good. But where is the proof that anyone else trusts you? Say who is behind it, even if it is new.
The page now: Proof Before Print / Your menu, proofread before it prints. / For independent cafes and bakeries changing their menu. You give the menu text; you get back print-ready text and a list of flags. / $9 per menu, up to 60 items / Before Capuccino 3.5 / Croisant + jam 4.00 / Soup of the day / After Cappuccino 3.50 / Croissant + jam 4.00 / Soup of the day — price missing, flagged for you / Example above,…
The Visitor, 88 out of 100, it stays: Named, honest about being new, and a menu I can check myself. Nine dollars for sixty items, I'd try it."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
