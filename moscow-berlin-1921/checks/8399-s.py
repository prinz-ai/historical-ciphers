groups = """
0120 3265 2004 3055 1319 4575 2904 4577 1093 0120 5558 1697 4358 2506
3565 1297 4465 2998 5261 2192 4055 2607 3268 2600 3966 2204 3362 2592
3055 2718 4553 2998 3250 2892 4253 1294 3366 1307 4165 1603 4265 2596
4963 2703 4364 1906 4962 1500 3463 1403 3053 1297 4264 1792 3955 2607
3066 206.......... 2124 4064 1914 3067 2993 4358 1998 3851 2403 4265
1590 3055 3792 4467 3909 3961 2114 4011 0120 7533 9933
""".split()
assert groups[0] == groups[9] == groups[-3] == "0120"
assert groups[-2:] == ["7533", "9933"]
body = groups[1:9] + groups[10:-3]
assert body[55] == "206.........."
body[55:56] = ["206?", "????"]
assert len(body) == 75
abc = "ПЕРВЫМАБГДЖЗИКЛНОСТУФХЦЧШЩЬЮЯ"
mask = ("37", "59", "13", "91")
pairs = [g[i:i+2] for g in body for i in (0, 2)]
def letter(x, i):
    if not x.isdigit():
        return "·"
    a, b = [(int(s)-int(t)) % 10 for s, t in zip(x, mask[i % 4])]
    j = 10*a + b
    return abc[j] if j < len(abc) else "·"
text = "".join(letter(x, i) for i, x in enumerate(pairs))
print(text)
for delta in range(4):
    end = "".join(letter(pairs[i], i+delta) for i in range(114, 150))
    print(delta, 36-end.count("·"), end)

assert text == 'МОСКВАПЯТЬОКТЯБРЯДВАОДИНГОДАСООБЩИТЕКАКОМУКУРСУКАКИЕВАЛЮТЫОБМЕНЕНЫДВАСПОЛОВИНОИМИЛЛИОНАНИКРУБЛЕИВЫДАННЫЕРАКОВСС···Т·КНАЧВТОРОДАБЕРЗИНОРДВАШЕСТЬТРИТЧК·'
assert len(text) == 150 and text.count("·") == 5
