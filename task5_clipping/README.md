# Task 5 – Clipping and viewports

Test window used everywhere: 10 ≤ x ≤ 30, 10 ≤ y ≤ 25, written as `(10, 10, 30, 25)`.

## 1. Cohen–Sutherland line clipping (`cohen_sutherland.py`)

The window edges, extended, divide the plane into nine regions. Each end point of a line gets a 4-bit region code, written T B R L as in the assignment test cases:

```
1001 | 1000 | 1010
-----+------+-----
0001 | 0000 | 0010
-----+------+-----
0101 | 0100 | 0110
```

| Bit | Value | Set when |
|---|---|---|
| L | 0001 | x < xmin |
| R | 0010 | x > xmax |
| B | 0100 | y < ymin |
| T | 1000 | y > ymax |

Steps (course notes, Unit 2):

1. Compute the codes of both end points.
2. If code1 OR code2 = 0000, both points are inside: accept the line.
3. If code1 AND code2 ≠ 0000, both points are outside on the same side: reject the line.
4. Otherwise take an end point that is outside, read its bits Left, Right, Bottom, Top, and at the first bit that is 1 compute the intersection with that window edge:
   - left / right edge: x = xmin or xmax, y = y1 + (y2 − y1)(x − x1)/(x2 − x1)
   - bottom / top edge: y = ymin or ymax, x = x1 + (x2 − x1)(y − y1)/(y2 − y1)
5. Replace the outside point by the intersection, compute its new code and go back to step 2.

### Pseudocode

```
CLIP_LINE(x1, y1, x2, y2, window)
    code1 <- REGION_CODE(x1, y1)
    code2 <- REGION_CODE(x2, y2)
    loop
        if (code1 OR code2) = 0 then return (x1, y1, x2, y2)      // accept
        if (code1 AND code2) != 0 then return NONE                // reject
        if code1 != 0 then out <- code1 else out <- code2
        if out has L then x <- xmin; y <- y1 + (y2-y1)*(xmin-x1)/(x2-x1)
        else if out has R then x <- xmax; y <- y1 + (y2-y1)*(xmax-x1)/(x2-x1)
        else if out has B then y <- ymin; x <- x1 + (x2-x1)*(ymin-y1)/(y2-y1)
        else y <- ymax; x <- x1 + (x2-x1)*(ymax-y1)/(y2-y1)
        if out = code1 then (x1, y1) <- (x, y); code1 <- REGION_CODE(x1, y1)
        else (x2, y2) <- (x, y); code2 <- REGION_CODE(x2, y2)
```

### Test results

| Segment | Codes | Expected | Result |
|---|---|---|---|
| (5, 15)–(35, 30) | 0001, 1010 | (10, 17.5)–(25, 25) | (10, 17.5)–(25, 25) |
| (0, 0)–(8, 30) | 0101, 1001, AND = 0001 | rejected | rejected |

Steps printed for the first segment:

```
Segment (5, 15)-(35, 30)
  codes: 0001 and 1010
  (5, 15) clipped at left   x = 10 -> (10, 17.5), new code 0000
  (35, 30) clipped at right  x = 30 -> (30, 27.5), new code 1000
  (30, 27.5) clipped at top    y = 25 -> (25, 25), new code 0000
  OR = 0000 -> accepted
  clipped to (10, 17.5)-(25, 25)
```

Full output: `output/test_results.txt`.

## 2. Point clipping (`point_clipping.py`)

A marker (x, y) is drawn only if xmin ≤ x ≤ xmax and ymin ≤ y ≤ ymax. Points on the window edge count as inside.

## 3. Sutherland–Hodgman polygon clipping (`sutherland_hodgman.py`)

To do. Expected result for the test triangle (15, 5), (35, 20), (20, 30): the hexagon (19, 25), (16, 10), (21.67, 10), (30, 16.25), (30, 23.33), (27.5, 25).

## 4. Window-to-viewport and two viewports (`viewport.py`)

To do. Needs the Task 1 canvas and line functions for drawing.
