import networkx as nx

def build_graph(functions):
    G = nx.DiGraph()
    for func in functions:
        G.add_node(func)
    return G