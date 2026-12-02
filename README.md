# Bio331 Odds & Ends (2026 Edition)

A repo with odds and ends to help with research projects. Last updated for Reed's Bio331 Fall 2026.

_AI Disclaimer_: Claude was used to generate an initial graph with a fixed layout for pyvis visualization.

## 1. Calling functions from files in other directory locations

The current directory is:

```
data/
  generate_data.py
figs/
out/
src/
  make_star.py
```
The `main()` function in `make_star.py` calls the `main()` function in `generate_data.py`. The way this is done is by adding the followig lines at the top of the file:

```
## To run functions from other files
import sys                  
from pathlib import Path

## add the top-level folder to Python's path - this is where Python looks for modules.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

## Import all functions from data/generate_data.py
import data.generate_data
```

To call a function from within `make_star.py`, use `data.generate_data.main()`.

## 2. Adding an entire directory to `.gitignore`

You can add any filename to the `.gitignore` file and it will not be considered for adding, committing, and pushing to the repo. This is especially useful for big data files or output files that can be generated from your code. To add an entire directory's contents to the `.gitignore` file, you can use the `*` wildcard:

```
# ignore all files in out/
out/*
```

## 3. Visualizing a graph with a _fixed_ layout & lots of attributes

When adding a node to a `pyvis` `Network` object, there are two additional parameters that can set the coordinates exactly for that node: `x` and `y`. For a node `n` with attributes (shape, color, etc.) `attributes`, add a node with a fixed position to a network object `net` like so:

```
x, y = positions[n] # get x/y coordinates for node n
net.add_node(n, x=x, y=y, physics=False, fixed=True, font={"size": 18}, **attributes)
```

The `**attributes` unpacks the dictionary into arguments. If `attributes = {'shape':'star','color':'r'}` then this would be expanded to 

```
net.add_node(n, x=x, y=y, physics=False, fixed=True, font={"size": 18}, shape='star', color='r')
```

In the `make_star.py`, the interactive layout is set to `False` (`toggle_physics`) so users can't move the nodes from the specified coordinates. The final image looks like this:

![star](figs/star.png)


