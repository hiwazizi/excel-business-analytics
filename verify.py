"""AI-assisted checks of the saved 2025 baselines. Run with Python assertions enabled."""
import openpyxl as xl
import os
if not __debug__:
    raise RuntimeError('Run without -O')
from pathlib import Path
from decimal import Decimal as D, ROUND_HALF_UP
os.chdir(Path(__file__).parent)

def money(v):
    return float(D(str(round(v, 6))).quantize(D('.01'), rounding=ROUND_HALF_UP))

def match(a, b):
    assert len(a) == len(b) and all((abs(x - y) < 1e-05 for x, y in zip(a, b))), (a, b)
for i, s in enumerate(['sales', 'fleet', 'payroll']):
    f = Path('.') / s / (s + '.xlsx')
    assert f.exists(), f
    book = xl.load_workbook(f, data_only=True)
    a = book['Analysis']
    data = list(book['Records'].values)[1:]
    master = {k: (cat, price, u) for k, cat, price, u in list(book['Reference'].values)[1:]}
    print(s, len(data), len(master))
    assert len(book['Dashboard']._charts) == 2 and len(book['Dashboard'].data_validations.dataValidation) == 1
    assert all((w.sheet_state == 'visible' and (not any((c.data_type == 'e' or c.comment for c in w._cells.values()))) for w in book))
    inputs = []
    assert len(data) == [1380, 960, 4160][i]
    assert len(master) == [25, 80, 80][i]
    for m, u, cat, k, x, rate, y, z, *actual in data:
        assert (cat, rate, u if i else y) == master[k]
        if not i:
            rev = money(x * rate * (1 - z))
            gp = money(rev - x * y)
            fee = money(max(gp, 0) * (0.2 if money(rate * (1 - z)) > 50 else 0.1))
            v = [rev, gp, fee, gp - fee]
        elif i == 1:
            v = [x, y + z, int(x > rate), int(y >= 600)]
        else:
            assert z.strftime('%b') == m
            ot = max(0, x - 40) * rate * 1.5
            reg = min(40, x) * rate
            gross = reg + ot + y
            v = [reg, ot, gross, gross - money(gross * 0.12)]
        match(v, actual)
        inputs.append((m, u, cat, v))

    def sums(idx=None, key=None):
        out = [sum((v[j] for m, u, c, v in inputs if idx == None or [m, u, c][idx] == key)) for j in range(4)]
        return out + [out[1] / out[2 if i == 2 else 0]]
    for r in list(range(2, 15)) + list(range(17, 22)):
        name, *nums = list(a.values)[r - 1][:6]
        match(sums(None if r == 14 else 0 if r < 14 else 2, name), nums)
        if r >= 14:
            print(name, [round(x, 4) for x in nums])
    match(sums()[:4], [[1177488, 288441, 57320.95, 231120.05], [1387838, 460038.85, 297, 74], [4531164.5, 257870.25, 4834034.75, 4253950.58]][i])
    assert book['Dashboard']['B4'].value == 'All'
    match([book['Dashboard'][cell].value for cell in ['B7', 'F7', 'J7', 'N7']], [sums()[j] for j in [[0, 1, 4, 3], [1, 4, 2, 3], [2, 1, 4, 3]][i]])
    print('Saved baseline checks passed')
