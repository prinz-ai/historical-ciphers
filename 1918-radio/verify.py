"""Reproduce the RICHI readings from the supplied historical transcripts.
Run with Python 3.9+ and no external libraries. Nothing is downloaded.
"""
from itertools import permutations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAIRS = ["".join(x) for x in product("ADFGVX", repeat=2)]
KEYWORD = "TRUPPENVERSCHIEBUNG"
# A question mark records a cell not resolved by the published evidence.
SQUARE_170 = "TRUPE? NVSC2H ?I?B1G 6A0D3F ?J9KLM OQWXYZ".replace(" ", "")
SQUARE_240 = "4ARUT1 OIFSKN 3?BZPV LD?JMX CWHQ2E ?G0?Y?".replace(" ", "")
RANKS_240 = [9, 12, 7, 11, 3, 8, 16, 6, 14, 2, 10, 15, 5, 13, 1, 4]
INSERTION = "VFFXXDXXVVXDXDXGXXAF"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_signs(name, expected):
    symbols = "".join((HERE / name).read_text(encoding="ascii").split())
    require(len(symbols) == expected and set(symbols) <= set("ADFGVX"), name)
    return symbols


def make_key(square):
    require(len(square) == len(PAIRS), "square size")
    known = square.replace("?", "")
    require(len(set(known)) == len(known), "duplicate cell")
    return dict(zip(PAIRS, square))


def transpose_order(size, columns):
    """Yield source indices in transmission order, including a ragged final row."""
    for col in columns:
        yield from range(col, size, len(columns))


def unpack(symbols, columns):
    stream = [""] * len(symbols)
    for offset, index in enumerate(transpose_order(len(stream), columns)):
        stream[index] = symbols[offset]
    require(all(stream) and len(stream) % 2 == 0, "invalid transposition")
    return ["".join(stream[i:i + 2]) for i in range(0, len(stream), 2)]


def decode(pairs, key):
    return "".join(key[pair] if "?" not in pair else "_" for pair in pairs)


def encrypt(plain, columns, key):
    back = {symbol: pair for pair, symbol in key.items() if symbol != "?"}
    stream = "".join(back[ch] for ch in plain)
    return "".join(stream[c::len(columns)] for c in columns)


def sevastopol():
    symbols = read_signs("richi-170.txt", 170)
    columns = sorted(range(len(KEYWORD)), key=KEYWORD.__getitem__)
    pairs = unpack(symbols, columns)
    key = make_key(SQUARE_170)
    print("170 / Uncertain cells:", decode(pairs, key))
    key["AX"] = "4"  # As read in the September post.
    raw = decode(pairs, key)
    require(raw == "EINENGLISCHERKREUZEREINLIEGXSEWASTOPOLXS4STENX"
                   "EINGESCHWADERDERXALLIIERTENFOLGT26STENX", "170 reading")
    require(encrypt(raw, columns, key) == symbols, "170 re-encryption")
    print("170 / September reading:", raw)

    # Horvat's proposed correction is coordinate 94, counting from 1.
    require(symbols[90:95] == "AVXFF", "170 group 19")
    amended = symbols[:93] + "V" + symbols[94:]
    revised = decode(unpack(amended, columns), key)
    require(revised == raw.replace("S4STEN", "24STEN"), "170 repair")
    require(encrypt(revised, columns, key) == amended, "170 repaired re-encryption")
    print("170 / Horvat with AX=4:", revised)


def versecz():
    symbols = read_signs("richi-240.txt", 220)
    columns = sorted(range(len(RANKS_240)), key=RANKS_240.__getitem__)
    key = make_key(SQUARE_240)
    masked = symbols[:160] + "?" * 20 + symbols[160:]
    partial = decode(unpack(masked, columns), key)
    require(partial.count("_") == 20 and partial.count("?") == 3, "240 missing data")
    print("240 / Gap left blank:", partial)

    restored = symbols[:160] + INSERTION + symbols[160:]
    pairs = unpack(restored, columns)
    plain = decode(pairs, key)
    require(plain == "ANXOXHXLXX11XARMEEXALPENKORPSRAUMXPETERREVEXVERBASZXX"
                     "21?X21?X?XRDDXLINIEXNAGYBESSKEREKXVERSECZXVERSECZX"
                     "VONSERBENBESETZTX", "240 reading")
    print("240 / Insertion applied:", plain)
    cells = [p for p in pairs if key[p] == "?"]
    require(cells == ["XA", "GF", "XX"], "240 unknown cells")

    # Verify every completion of the five unmapped digits. Only three occur here.
    blanks = [p for p in PAIRS if key[p] == "?"]
    variants = set()
    for values in permutations("56789"):
        filled = dict(key, **dict(zip(blanks, values)))
        reading = decode(pairs, filled)
        encoded = encrypt(reading, columns, filled)
        require(encoded == restored, "240 re-encryption")
        require(encoded[:160] + encoded[180:] == symbols, "240 original")
        variants.add(reading)
    require(len(variants) == 60, "240 digit alternatives")
    print("240 / Distinct readings across 120 assignments:", len(variants))
    for digits in ("796", "976"):
        candidate = decode(pairs, {**key, **dict(zip(cells, digits))})
        require(candidate in variants, "240 historical reading")
        print("240 / Conditional on XA, GF, XX =", digits, candidate)


if __name__ == "__main__":
    sevastopol()
    versecz()
