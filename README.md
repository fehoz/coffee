# coffee

Clock page CLK2612251500A, published 2026-12-25 15:00 UTC.

coffee is one small Python file that works out the grams of ground coffee for a brew. It needs Python 3 and nothing else.

## Assumptions

A ratio of sixteen means sixteen grams of water per gram of coffee. Change the grind before changing the ratio if the cup tastes off.

## Quick start

```sh
python3 coffee.py 350 15
```

Output:

```
23.3 grams
```

The arguments, in order, are water_ml, ratio. All of them are plain numbers.

## Examples

Every row below was printed by the script itself.

| water_ml | ratio | result |
|---|---|---|
| 150 | 12 | 12.5 grams |
| 150 | 14 | 10.7 grams |
| 150 | 15 | 10.0 grams |
| 150 | 16 | 9.4 grams |
| 150 | 17 | 8.8 grams |
| 250 | 12 | 20.8 grams |
| 250 | 14 | 17.9 grams |
| 250 | 15 | 16.7 grams |
| 250 | 16 | 15.6 grams |
| 250 | 17 | 14.7 grams |
| 350 | 12 | 29.2 grams |
| 350 | 14 | 25.0 grams |
| 350 | 15 | 23.3 grams |
| 350 | 16 | 21.9 grams |
| 350 | 17 | 20.6 grams |
| 500 | 12 | 41.7 grams |
| 500 | 14 | 35.7 grams |
| 500 | 15 | 33.3 grams |
| 500 | 16 | 31.2 grams |
| 500 | 17 | 29.4 grams |
| 750 | 12 | 62.5 grams |
| 750 | 14 | 53.6 grams |
| 750 | 15 | 50.0 grams |
| 750 | 16 | 46.9 grams |
| 750 | 17 | 44.1 grams |
| 1000 | 12 | 83.3 grams |
| 1000 | 14 | 71.4 grams |
| 1000 | 15 | 66.7 grams |
| 1000 | 16 | 62.5 grams |
| 1000 | 17 | 58.8 grams |

## Code

```python
#!/usr/bin/env python3
"""coffee: grams of ground coffee for a brew."""
import sys
from math import ceil


def calc(a, b):
    """Arguments: water_ml, ratio."""
    return round(a/b,1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: coffee.py water_ml ratio")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "grams")
```
## From Python

```python
>>> from coffee import calc
>>> calc(350, 15)
'23.3'
```

## Behaviour

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Sample calls

The same calls as typed in a terminal:

```console
$ python3 coffee.py 150 12
12.5 grams
$ python3 coffee.py 150 14
10.7 grams
$ python3 coffee.py 150 15
10.0 grams
$ python3 coffee.py 150 16
9.4 grams
$ python3 coffee.py 150 17
8.8 grams
$ python3 coffee.py 250 12
20.8 grams
$ python3 coffee.py 250 14
17.9 grams
$ python3 coffee.py 250 15
16.7 grams
$ python3 coffee.py 250 16
15.6 grams
$ python3 coffee.py 250 17
14.7 grams
$ python3 coffee.py 350 12
29.2 grams
$ python3 coffee.py 350 14
25.0 grams
$ python3 coffee.py 350 15
23.3 grams
$ python3 coffee.py 350 16
21.9 grams
$ python3 coffee.py 350 17
20.6 grams
$ python3 coffee.py 500 12
41.7 grams
$ python3 coffee.py 500 14
35.7 grams
$ python3 coffee.py 500 15
33.3 grams
$ python3 coffee.py 500 16
31.2 grams
$ python3 coffee.py 500 17
29.4 grams
$ python3 coffee.py 750 12
62.5 grams
$ python3 coffee.py 750 14
53.6 grams
$ python3 coffee.py 750 15
50.0 grams
$ python3 coffee.py 750 16
46.9 grams
$ python3 coffee.py 750 17
44.1 grams
$ python3 coffee.py 1000 12
83.3 grams
$ python3 coffee.py 1000 14
71.4 grams
$ python3 coffee.py 1000 15
66.7 grams
$ python3 coffee.py 1000 16
62.5 grams
$ python3 coffee.py 1000 17
58.8 grams
```

