# COME5101 Computer Graphics Systems – Task 5: Clipping and viewports

Group assignment: *Building a 2D graphics toolkit* (University of Bamenda, NAHPI, 2026/2027).
This repository holds Task 5 only. It will be handed to the coordinator to be joined with the other tasks.

## Task 5 requirements (6 marks)

1. Cohen–Sutherland line clipping, Sutherland–Hodgman polygon clipping and point clipping for markers.
2. Window-to-viewport transformation: the same scene in two viewports side by side (an overview and a zoomed window moved with the arrow keys).
3. Print the region codes and each intermediate polygon so the steps can be checked.

## Who does what

| Part | File | Member | Status |
|---|---|---|---|
| Cohen–Sutherland line clipping | `task5_clipping/cohen_sutherland.py` | Member 1 | done |
| Point clipping | `task5_clipping/point_clipping.py` | Member 1 | done |
| Sutherland–Hodgman polygon clipping | `task5_clipping/sutherland_hodgman.py` | Member 2 | to do |
| Window-to-viewport and two viewports | `task5_clipping/viewport.py` | Member 2 | to do |
| Tests | `task5_clipping/test_clipping.py` | both | lines and points done |

## Structure

```
task5_clipping/
    cohen_sutherland.py     line clipping with region codes
    point_clipping.py       point clipping for markers
    sutherland_hodgman.py   polygon clipping (to do)
    viewport.py             window-to-viewport and two-viewport demo (to do)
    test_clipping.py        tests against the expected results in the assignment
    output/                 test output and screenshots for the report
```

## Conventions (agreed for the whole group)

- Python 3 only.
- A point is a tuple `(x, y)`, y increasing upwards, as in the course notes.
- A window or viewport is a tuple `(xmin, ymin, xmax, ymax)`.
- No library functions that draw, fill, transform or clip. Drawing will use the Task 1 canvas (`set_pixel`) and Bresenham line.

## How to run

```
cd task5_clipping
python test_clipping.py        # all Task 5 tests
python cohen_sutherland.py     # the two line test cases, step by step
python point_clipping.py       # point clipping example
```

## Functions for the coordinator (Task 6)

```python
from cohen_sutherland import clip_line          # clip_line(x1, y1, x2, y2, window) -> (x1, y1, x2, y2) or None
from point_clipping import clip_point           # clip_point(x, y, window) -> True / False
from sutherland_hodgman import clip_polygon     # clip_polygon(vertices, window) -> list of vertices
from viewport import window_to_viewport         # window_to_viewport(xw, yw, window, viewport) -> (xv, yv)
```

## Contributing (Member 2)

```
git clone <repo url>
cd COME5101-Task5-Clipping
# write sutherland_hodgman.py and viewport.py
cd task5_clipping && python test_clipping.py
git add .
git commit -m "Sutherland-Hodgman polygon clipping"
git push
```

Pull before you start (`git pull`) so we do not overwrite each other's work.
