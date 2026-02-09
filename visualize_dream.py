import matplotlib.pyplot as plt
import networkx as nx
import random
from rem_engine import MemoryGraph, populate_mock_data

def visualize_dream():
    """
    Generates a memory graph, finds a dream path, and visualizes it.
    """
    # 1. Generate a random memory graph
    rem = MemoryGraph()
    populate_mock_data(rem)
    G = rem.graph
    
    # 2. Run a dream_walk between two random nodes
    nodes = list(G.nodes)
    if len(nodes) < 2:
        print("Not enough nodes to visualize.")
        return
        
    start_node, end_node = random.sample(nodes, 2)
    path = rem.dream_walk(start_node, end_node)
    
    # Set up the plot
    plt.figure(figsize=(12, 10))
    pos = nx.spring_layout(G, seed=42)  # Consistent layout
    
    # 3. Plotting
    # Draw all nodes as grey dots
    nx.draw_networkx_nodes(G, pos, node_size=700, node_color='lightgrey', alpha=0.8)
    nx.draw_networkx_labels(G, pos, font_size=10, font_family='sans-serif')
    
    # Separate edges by strength
    strong_edges = [(u, v) for u, v, d in G.edges(data=True) if d['strength'] > 0.5]
    weak_edges = [(u, v) for u, v, d in G.edges(data=True) if d['strength'] <= 0.5]
    
    # Draw "Strong" edges (Strength > 0.5) as thick, dark lines
    nx.draw_networkx_edges(G, pos, edgelist=strong_edges, width=2.5, edge_color='black', alpha=0.6, arrows=True)
    
    # Draw "Weak" edges (Strength <= 0.5) as thin, faint lines
    nx.draw_networkx_edges(G, pos, edgelist=weak_edges, width=1.0, edge_color='gray', alpha=0.3, arrows=True)
    
    # 4. Highlight the Dream Path: Draw the path found in Bold Red
    if path:
        path_edges = list(zip(path, path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, width=5.0, edge_color='red', alpha=1.0, arrows=True)
        print(f"Dream path found: {' -> '.join(path)}")
    else:
        print(f"No path found between '{start_node}' and '{end_node}'.")
    
    plt.title(f"REM Memory Consolidation: '{start_node}' to '{end_node}'", fontsize=15)
    plt.axis('off')
    
    # 5. Save the image
    output_filename = "dream_state.png"
    plt.savefig(output_filename, bbox_inches='tight')
    plt.close()
    print(f"Visualization saved as '{output_filename}'.")

if __name__ == "__main__":
    visualize_dream()
    # Try multiple times if a path isn't found on the first try
    # (Optional, but ensures the 'highlight' requirement is met in the sample output)
