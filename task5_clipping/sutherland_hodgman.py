# COME5101 Computer Graphics Systems - Group assignment
# Task 5 (part 2): Sutherland-Hodgman polygon clipping
#
# TO DO (second Task 5 member)
#
# The polygon is a list of vertices [(x1, y1), (x2, y2), ...] and the
# window is (xmin, ymin, xmax, ymax), y increasing upwards.
#
# Clip the polygon against each window edge in turn
# (left, right, bottom, top). For every polygon edge from vertex S to
# vertex P there are four cases (course notes, Unit 2):
#   1. S inside,  P inside  -> output P
#   2. S inside,  P outside -> output the intersection
#   3. S outside, P outside -> output nothing
#   4. S outside, P inside  -> output the intersection, then P
#
# Intersections (course notes):
#   left/right edge:  IX = xmin or xmax,  IY = slope*(IX - x1) + y1
#   bottom/top edge:  IY = ymin or ymax,  IX = x1 + (IY - y1) / slope
#
# The assignment asks to print each intermediate polygon, so print
# the vertex list after every edge.
#
# Test case (window 10 <= x <= 30, 10 <= y <= 25):
#   triangle (15, 5), (35, 20), (20, 30)
#   -> hexagon (19, 25), (16, 10), (21.67, 10), (30, 16.25), (30, 23.33), (27.5, 25)
#   (start and direction may differ)


def clip_polygon(vertices, window, show_steps=False):
    raise NotImplementedError("Sutherland-Hodgman not written yet")


if __name__ == "__main__":
    window = (10, 10, 30, 25)
    clip_polygon([(15, 5), (35, 20), (20, 30)], window, show_steps=True)
