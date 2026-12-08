# COME5101 Computer Graphics Systems - Group assignment
# Task 5 (part 1): Cohen-Sutherland line clipping
#
# The window is given as (xmin, ymin, xmax, ymax), y increasing upwards.
#
# Every end point gets a 4-bit region code. The bits are written in the
# order T B R L, the same way as the test cases in the assignment:
#
#        1001 | 1000 | 1010
#        -----+------+-----
#        0001 | 0000 | 0010        0000 = inside the window
#        -----+------+-----
#        0101 | 0100 | 0110
#
#   L (value 1) : x < xmin   (left of the window)
#   R (value 2) : x > xmax   (right of the window)
#   B (value 4) : y < ymin   (below the window)
#   T (value 8) : y > ymax   (above the window)

INSIDE = 0   # 0000
LEFT = 1     # 0001
RIGHT = 2    # 0010
BOTTOM = 4   # 0100
TOP = 8      # 1000


def region_code(x, y, window):
    xmin, ymin, xmax, ymax = window
    code = INSIDE
    if x < xmin:
        code = code | LEFT
    elif x > xmax:
        code = code | RIGHT
    if y < ymin:
        code = code | BOTTOM
    elif y > ymax:
        code = code | TOP
    return code


def code_to_str(code):
    # 4 bits, e.g. 1010
    return format(code, '04b')


def num(v):
    # print 10.0 as 10 and 17.5 as 17.5
    v = round(v, 2)
    if v == int(v):
        return str(int(v))
    return str(v)


def clip_line(x1, y1, x2, y2, window, show_steps=False):
    """Clip the segment (x1,y1)-(x2,y2) to the window.

    Returns (x1, y1, x2, y2) of the visible part, or None if the
    whole segment is outside. With show_steps=True the region codes
    and every intersection are printed so the steps can be checked.
    """
    xmin, ymin, xmax, ymax = window

    code1 = region_code(x1, y1, window)
    code2 = region_code(x2, y2, window)

    if show_steps:
        print("Segment (%s, %s)-(%s, %s)" % (num(x1), num(y1), num(x2), num(y2)))
        print("  codes: %s and %s" % (code_to_str(code1), code_to_str(code2)))

    while True:
        # trivial accept: both end points inside (OR = 0000)
        if (code1 | code2) == 0:
            if show_steps:
                print("  OR = 0000 -> accepted")
                print("  clipped to (%s, %s)-(%s, %s)" % (num(x1), num(y1), num(x2), num(y2)))
            return (x1, y1, x2, y2)

        # trivial reject: both end points on the same outside side (AND != 0000)
        if (code1 & code2) != 0:
            if show_steps:
                print("  AND = %s -> trivially rejected" % code_to_str(code1 & code2))
            return None

        # the line may cross the window: take an end point that is outside
        if code1 != 0:
            code_out = code1
        else:
            code_out = code2

        # read the bits Left, Right, Bottom, Top (as in the course notes)
        # and find the intersection with that window edge
        if code_out & LEFT:
            x = xmin
            y = y1 + (y2 - y1) * (xmin - x1) / (x2 - x1)
            edge = "left   x = %s" % num(xmin)
        elif code_out & RIGHT:
            x = xmax
            y = y1 + (y2 - y1) * (xmax - x1) / (x2 - x1)
            edge = "right  x = %s" % num(xmax)
        elif code_out & BOTTOM:
            y = ymin
            x = x1 + (x2 - x1) * (ymin - y1) / (y2 - y1)
            edge = "bottom y = %s" % num(ymin)
        else:
            y = ymax
            x = x1 + (x2 - x1) * (ymax - y1) / (y2 - y1)
            edge = "top    y = %s" % num(ymax)

        # replace the outside end point by the intersection and repeat
        if code_out == code1:
            old = (x1, y1)
            x1, y1 = x, y
            code1 = region_code(x1, y1, window)
            new_code = code1
        else:
            old = (x2, y2)
            x2, y2 = x, y
            code2 = region_code(x2, y2, window)
            new_code = code2

        if show_steps:
            print("  (%s, %s) clipped at %s -> (%s, %s), new code %s"
                  % (num(old[0]), num(old[1]), edge, num(x), num(y), code_to_str(new_code)))


if __name__ == "__main__":
    window = (10, 10, 30, 25)   # 10 <= x <= 30, 10 <= y <= 25
    clip_line(5, 15, 35, 30, window, show_steps=True)
    print()
    clip_line(0, 0, 8, 30, window, show_steps=True)
