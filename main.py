import os

TEXT = """Midnight Espresso Vanilla, 50.0g eau de parfum (18%): bitter black coffee over dark vanilla, flowers held back, patchouli and cedar keeping it deep, not cafe.
Cosmetic-grade only, no food extracts. 0.01g scale.
Base: vanilla absolute 1.7g, vanillin 0.9g, patchouli 0.9g, cedarwood 0.7g (4.2g).
Heart: black coffee absolute 2.4g, jasmine absolute 0.8g (7.4g).
Top: orange blossom 0.7g, pear accord 0.6g, pink pepper 0.3g (9.0g).
1. Dissolve vanillin in 10.0g perfumer's alcohol, warm water bath.
2. Add base, heart, top, swirling after each layer.
3. Add alcohol to 50.0g (41.0g total). Cap, label mix date.
Macerate sealed, cool, dark, 28 days; shake daily week 1. QC day 14/28: if dessert-sweet, add 0.1g coffee absolute, rest 7 days; if harsh, add 0.1g vanilla. Chill 24h, filter, bottle.
WARNING: patch-test inner elbow 24h first; wash off, stop if redness or itching. Keep off broken skin, from eyes/flame. If an IFRA Cat.4 supplier limit is lower, cut that material gram-for-gram for alcohol.
"""

assert 960 <= len(TEXT) <= 1000, len(TEXT)
assert abs(1.7 + 0.9 + 0.9 + 0.7 - 4.2) < 1e-9
assert abs(4.2 + 2.4 + 0.8 - 7.4) < 1e-9
assert abs(7.4 + 0.7 + 0.6 + 0.3 - 9.0) < 1e-9
assert abs(9.0 + 41.0 - 50.0) < 1e-9
for note in ("coffee", "vanilla", "jasmine", "orange blossom", "pear",
             "pink pepper", "patchouli", "cedar"):
    assert note in TEXT.lower(), note

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
