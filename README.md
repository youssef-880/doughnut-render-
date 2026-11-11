# Doughnut Render

A spinning 3D donut drawn with ASCII characters in the terminal, in pure Python. It is
a port of Andy Sloane's famous `donut.c`: points on a torus are rotated, projected onto
an 80x24 grid, depth-sorted with a z-buffer, and shaded by how much they face the light.

## Run

Needs Python 3.8 or newer and a terminal at least 80 columns wide. No packages to install.

```bash
python donut.py
```

Press Ctrl+C to stop.
