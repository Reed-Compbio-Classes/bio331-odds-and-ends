import math

def main():
	# This code makes a star. 
	# Hard-coded with help from Claude.

	nodes = {
		"A": dict(label="Node A", shape="star", color="#e74c3c", size=35, borderWidth=3, title="Star-shaped, red"),
		"B": dict(label="Node B", shape="square", color="#3498db", size=25, borderWidth=1, title="Square, blue"),
		"C": dict(label="Node C", shape="triangle", color="#2ecc71", size=30, borderWidth=2, title="Triangle, green"),
		"D": dict(label="Node D", shape="diamond", color="#f1c40f", size=30, borderWidth=2, title="Diamond, yellow"),
		"E": dict(label="Node E", shape="dot", color="#9b59b6", size=20, borderWidth=4, title="Dot, purple"),
	}

	edges = [
		("A", "C", dict(label="thick", color="#34495e", width=8, title="Thick solid edge")),
		("C", "E", dict(label="dashed", color="#e67e22", width=3, dashes=True, title="Dashed edge")),
		("E", "B", dict(label="arrow", color="#16a085", width=4, arrows="to", title="Directed edge")),
		("B", "D", dict(label="dotted", color="#c0392b", width=2, dashes=[2, 6], title="Dotted edge")),
		("D", "A", dict(label="two-way", color="#7f8c8d", width=5, arrows="to, from", title="Bidirectional edge")),
	]

	# Generate the layout coordinates for a star.
	R = 300
	order = ["A", "B", "C", "D", "E"]
	positions = {} # (node,(x-coord,y-coord)) key-value pairs
	for i, n in enumerate(order):
		angle = math.pi / 2 + 2 * math.pi * i / 5 # start at top, go counter-clockwise
		positions[n] = (R * math.cos(angle), -R * math.sin(angle)) # flip y (vis.js y points down)

	return nodes,edges,positions

if __name__ == "__main__":
	main()