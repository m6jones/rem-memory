import antigravity
import random
from rem_engine import MemoryGraph, populate_mock_data

def synthesize_dream(path):
    """
    Simulates generating a story from a dream path.
    Placeholder for an LLM call.
    """
    if not path:
        return "The dream dissolves into static..."
    
    narrative = " -> ".join(path)
    story_templates = [
        f"In a strange sequence of events, {path[0]} slowly morphed into {path[-1]}, passing through {', '.join(path[1:-1])}.",
        f"You find yourself within {path[0]}. Unexpectedly, a bridge of {', '.join(path[1:-1])} leads you directly to the realization of {path[-1]}.",
        f"The essence of {path[0]} resonates through {', '.join(path[1:-1])} until it consolidates into the memory of {path[-1]}."
    ]
    
    story = random.choice(story_templates)
    return f"Dream Narrative: {narrative}\nStory: {story}"

def run_dream_cycle():
    """
    Executes the dream loop: finds unconnected nodes and performs a dream walk.
    """
    rem = MemoryGraph()
    populate_mock_data(rem)
    
    nodes = list(rem.graph.nodes)
    if len(nodes) < 2:
        print("Not enough memories to dream.")
        return

    # Select two random nodes that are NOT directly connected
    unconnected_pairs = []
    for u in nodes:
        for v in nodes:
            if u != v and not rem.graph.has_edge(u, v):
                unconnected_pairs.append((u, v))
    
    if not unconnected_pairs:
        print("All memories are directly connected. No new connections to explore in the dream.")
        # Fallback to any pair if no unconnected pairs exist (unlikely with random mockup)
        start_node, end_node = random.sample(nodes, 2)
    else:
        start_node, end_node = random.choice(unconnected_pairs)

    print(f"--- Initiating Dream Cycle: '{start_node}' to '{end_node}' ---")
    
    path = rem.dream_walk(start_node, end_node)
    
    if path:
        print("Weakest Path (Least resistance) discovered:")
        print(synthesize_dream(path))
    else:
        print(f"The connection between '{start_node}' and '{end_node}' remains obscured. No path found.")

if __name__ == "__main__":
    # Run the dream cycle 3 times for demonstration
    for i in range(1, 4):
        print(f"\n[DREAM SESSION #{i}]")
        run_dream_cycle()
