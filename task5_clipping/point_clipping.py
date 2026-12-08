# COME5101 Computer Graphics Systems - Group assignment
# Task 5 (part 1): point clipping for markers
#
# A point (x, y) is kept only if
#     xmin <= x <= xmax  and  ymin <= y <= ymax
# The window is (xmin, ymin, xmax, ymax), y increasing upwards.


def clip_point(x, y, window):
    xmin, ymin, xmax, ymax = window
    return xmin <= x <= xmax and ymin <= y <= ymax


def clip_points(points, window):
    # keep only the markers that are inside the window
    kept = []
    for (x, y) in points:
        if clip_point(x, y, window):
            kept.append((x, y))
    return kept


if __name__ == "__main__":
    window = (10, 10, 30, 25)
    markers = [(5, 15), (10, 10), (20, 20), (30, 25), (31, 20), (20, 26)]
    for (x, y) in markers:
        if clip_point(x, y, window):
            print("(%d, %d) inside  -> drawn" % (x, y))
        else:
            print("(%d, %d) outside -> clipped" % (x, y))
