# COME5101 Computer Graphics Systems - Group assignment
# Task 5 (part 3): window-to-viewport transformation and two viewports
#
# TO DO (second Task 5 member)
#
# Window   (world coordinates):  (xwmin, ywmin, xwmax, ywmax)
# Viewport (screen coordinates): (xvmin, yvmin, xvmax, yvmax)
#
#   sx = (xvmax - xvmin) / (xwmax - xwmin)
#   sy = (yvmax - yvmin) / (ywmax - ywmin)
#   xv = xvmin + (xw - xwmin) * sx
#   yv = yvmin + (yw - ywmin) * sy
#
# Demo to build:
#   - the same scene in two viewports side by side
#   - left viewport: overview of the whole scene
#   - right viewport: zoomed window, moved with the arrow keys
#   - clip everything to the window first (clip_line, clip_polygon,
#     clip_point), then map it to the viewport and draw it with the
#     Task 1 canvas and line functions (no library drawing functions)


def window_to_viewport(xw, yw, window, viewport):
    raise NotImplementedError("window-to-viewport not written yet")


def run_demo():
    raise NotImplementedError("two-viewport demo not written yet")


if __name__ == "__main__":
    run_demo()
