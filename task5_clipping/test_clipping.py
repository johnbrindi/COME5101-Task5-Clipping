# COME5101 Computer Graphics Systems - Group assignment
# Task 5: tests against the expected results given in the assignment
#
# Run:  python test_clipping.py

from cohen_sutherland import clip_line, region_code, code_to_str
from point_clipping import clip_point
from sutherland_hodgman import clip_polygon

WINDOW = (10, 10, 30, 25)   # 10 <= x <= 30, 10 <= y <= 25

passed = 0
failed = 0


def check(name, ok):
    global passed, failed
    if ok:
        passed += 1
        print("PASS  " + name)
    else:
        failed += 1
        print("FAIL  " + name)


def close(a, b):
    return abs(a - b) < 0.01


print("=== Cohen-Sutherland line clipping ===")

# Test 1: (5, 15)-(35, 30): codes 0001 and 1010 -> (10, 17.5)-(25, 25)
check("codes of (5,15) and (35,30) are 0001 and 1010",
      code_to_str(region_code(5, 15, WINDOW)) == "0001" and
      code_to_str(region_code(35, 30, WINDOW)) == "1010")
r = clip_line(5, 15, 35, 30, WINDOW, show_steps=True)
check("(5,15)-(35,30) clipped to (10,17.5)-(25,25)",
      r is not None and close(r[0], 10) and close(r[1], 17.5)
      and close(r[2], 25) and close(r[3], 25))
print()

# Test 2: (0, 0)-(8, 30): codes 0101 and 1001, AND = 0001 -> rejected
check("codes of (0,0) and (8,30) are 0101 and 1001",
      code_to_str(region_code(0, 0, WINDOW)) == "0101" and
      code_to_str(region_code(8, 30, WINDOW)) == "1001")
r = clip_line(0, 0, 8, 30, WINDOW, show_steps=True)
check("(0,0)-(8,30) trivially rejected", r is None)
print()

# extra: line fully inside is kept as it is
r = clip_line(12, 12, 28, 20, WINDOW, show_steps=True)
check("(12,12)-(28,20) accepted unchanged", r == (12, 12, 28, 20))
print()

# extra: AND = 0000 at first, but the line still misses the window
r = clip_line(0, 22, 14, 32, WINDOW, show_steps=True)
check("(0,22)-(14,32) rejected after one clip", r is None)
print()

print("=== Point clipping ===")
check("(20,20) inside", clip_point(20, 20, WINDOW))
check("(10,25) on the corner is inside", clip_point(10, 25, WINDOW))
check("(5,15) outside", not clip_point(5, 15, WINDOW))
check("(20,26) outside", not clip_point(20, 26, WINDOW))
print()

print("=== Sutherland-Hodgman polygon clipping ===")
try:
    poly = clip_polygon([(15, 5), (35, 20), (20, 30)], WINDOW, show_steps=True)
    expected = [(19, 25), (16, 10), (21.67, 10), (30, 16.25), (30, 23.33), (27.5, 25)]
    ok = len(poly) == 6
    for (ex, ey) in expected:
        if not any(close(px, ex) and close(py, ey) for (px, py) in poly):
            ok = False
    check("triangle clipped to the hexagon", ok)
except NotImplementedError:
    print("SKIP  not written yet")
print()

print("%d passed, %d failed" % (passed, failed))
