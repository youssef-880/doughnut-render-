"""Spinning ASCII donut in the terminal (after Andy Sloane's donut.c).

Each frame projects points on a torus onto an 80x24 grid, keeps the nearest point per
cell in a z-buffer, and shades it by its surface normal. Press Ctrl+C to stop.
"""

import os
import sys
import time
from math import cos, sin

WIDTH, HEIGHT = 80, 24
SHADES = ".,-~:;=!*#$@"


def render_frame(a: float, b: float) -> str:
    zbuf = [0.0] * (WIDTH * HEIGHT)
    screen = [" "] * (WIDTH * HEIGHT)
    sin_a, cos_a, sin_b, cos_b = sin(a), cos(a), sin(b), cos(b)
    j = 0.0
    while j < 6.28:  # around the tube
        cos_j, sin_j = cos(j), sin(j)
        i = 0.0
        while i < 6.28:  # around the ring
            sin_i, cos_i = sin(i), cos(i)
            h = cos_j + 2
            depth = 1 / (sin_i * h * sin_a + sin_j * cos_a + 5)  # 1/z, bigger is nearer
            t = sin_i * h * cos_a - sin_j * sin_a
            x = int(40 + 30 * depth * (cos_i * h * cos_b - t * sin_b))
            y = int(12 + 15 * depth * (cos_i * h * sin_b + t * cos_b))
            o = x + WIDTH * y
            light = int(8 * ((sin_j * sin_a - sin_i * cos_j * cos_a) * cos_b
                             - sin_i * cos_j * sin_a - sin_j * cos_a - cos_i * cos_j * sin_b))
            if 0 < y < HEIGHT and 0 < x < WIDTH and depth > zbuf[o]:
                zbuf[o] = depth
                screen[o] = SHADES[max(light, 0)]
            i += 0.02
        j += 0.07
    return "\n".join("".join(screen[r * WIDTH:(r + 1) * WIDTH]) for r in range(HEIGHT))


def main() -> None:
    if os.name == "nt":
        os.system("")  # turns on ANSI escape codes in the Windows console
    a = b = 0.0
    sys.stdout.write("\x1b[2J\x1b[?25l")  # clear once, hide cursor
    try:
        while True:
            # Move the cursor home and overwrite, instead of clearing: no flicker.
            sys.stdout.write("\x1b[H" + render_frame(a, b))
            sys.stdout.flush()
            a += 0.04
            b += 0.02
            time.sleep(0.01)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\x1b[?25h\n")  # show cursor again


if __name__ == "__main__":
    main()
