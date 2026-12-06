# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/zenganteng0987/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/zenganteng0987/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that sorts file names the way a person would — `photo2.jpg` before `photo10.jpg` — by splitting each name on its digit runs and comparing the numbers as numbers.

## The line

```python
print(sorted(['photo10.jpg', 'photo2.jpg', 'photo1.jpg'], key=lambda s: [int(t) if t.isdigit() else t for t in __import__('re').split(r'(\d+)', s)]))
```

Run it and it prints:

```
['photo1.jpg', 'photo2.jpg', 'photo10.jpg']
```

## Why it works

`re.split(r'(\d+)', s)` splits on digit runs but keeps them (the capturing group), so `'photo10.jpg'` becomes `['photo', '10', '.jpg']`. `int(t) if t.isdigit() else t` turns the digit chunks into real numbers, and plain `sorted` then compares `2 < 10` instead of `'10' < '2'`. One line, no import at the top, no extra state — the same key drops into any `sorted` call.

## Run

```sh
python3 main.py   # writes the line to /output/entry.txt
```

Entry for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on make.fun, by [@zenganteng0987](https://make.fun/r/7z4nfrpv).
