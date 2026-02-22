from flask import Flask, request, jsonify
from parser import parse_file
from graph_builder import build_graph
from blast_radius import analyze_impact

app = Flask(__name__)

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    change_function = data.get("function")

    functions = parse_file("../sample_codebase/app.py")
    graph = build_graph(functions)
    impacted = analyze_impact(graph, change_function)

    return jsonify({
        "changed_function": change_function,
        "impacted_components": impacted
    })

if __name__ == "__main__":
    app.run(debug=True)