from pyvis.network import Network

## To run functions from other files
import sys                  
from pathlib import Path
## add the top-level folder to Python's path - this is where Python looks for modules.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
## Import all functions from data/generate_data.py
import data.generate_data
## To call a function: data.generate_data.main()

def main():

    # generate data.
    nodes,edges,positions = data.generate_data.main()

    # make a network - specify the pixel size.
    net = Network(height="700px", width="100%", bgcolor="#ffffff", font_color="#222222", directed=False)

    # for every node, get the position
    # of that node and add it with its
    # special addtributes. Font size is 18pt. 
    for n, attributes in nodes.items():
        x, y = positions[n]
        net.add_node(n, x=x, y=y, physics=False, fixed=True, font={"size": 18}, **attributes)

    # for every edge, add the it with its
    # special attributes. The labels are 
    # 14pt font and labeled in the middle of the edge.
    for src, dst, attributes in edges:
        net.add_edge(src, dst, font={"size": 14, "align": "middle"}, **attributes)

    # fix the layout and don't let users modify it.
    net.toggle_physics(False)
    net.set_edge_smooth("continuous")

    # write the file to the out/ directory.
    net.write_html("out/star_graph.html")
    return


if __name__ == "__main__":
    main()