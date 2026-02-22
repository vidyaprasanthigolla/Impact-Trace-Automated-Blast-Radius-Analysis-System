from backend.parser import parse_file
from backend.graph_builder import build_graph
from change_intent import get_change_intent
from backend.blast_radius import analyze_impact

functions = parse_file("sample_codebase/app.py")
graph = build_graph(functions)
change = get_change_intent()

impact = analyze_impact(graph, "get_user")

print("Change:", change)
print("Impacted Components:", impact)