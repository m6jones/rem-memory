import networkx as nx
from rem_engine import MemoryGraph, populate_mock_data

def run_scout_report():
    print("--- Project REM: Scout Report Experiment ---")
    
    # 1. Initialize Memory Graph
    rem = MemoryGraph()
    
    # 2. Add Specific "Orphan" Concepts
    # We want to force a path: Ancient Rome -> Aqueducts -> Flow Control -> Python Coding
    
    # Add nodes (optional, add_edge creates them, but good for clarity)
    concepts = ["Ancient Rome", "Aqueducts", "Flow Control", "Python Coding"]
    for c in concepts:
        rem.graph.add_node(c)
        
    # 3. Add Edges with LOW strength (Low Gravity = Easy to traverse in Dream Mode)
    # Remember: Strength 0.1 is "Weak" in standard model, but "Low Cost" in Anti-Gravity.
    # We are simulating that these are "weak" associations that standard RAG would miss.
    
    # Direct connections for the dream path
    rem.add_memory("Ancient Rome", "Aqueducts", 0.2)
    rem.add_memory("Aqueducts", "Flow Control", 0.1) # The creative leap!
    rem.add_memory("Flow Control", "Python Coding", 0.2)
    
    # Add some "distractor" strong edges to show why Control fails? 
    # Actually, let's just focus on the success of the Dream Path for this script.
    
    # 4. Run Dream Walk
    start_node = "Ancient Rome"
    end_node = "Python Coding"
    
    print(f"\nAttempting Dream Walk from '{start_node}' to '{end_node}'...")
    path = rem.dream_walk(start_node, end_node)
    
    if path:
        print("\n[SUCCESS] Anti-Gravity Path Discovered:")
        for i in range(len(path) - 1):
            u, v = path[i], path[i+1]
            strength = rem.graph[u][v]['strength']
            print(f"  {u} --({strength})--> {v}")
            
        print(f"\nNarrative Bridge Constructed: {' -> '.join(path)}")
        
        # Synthesize the "Dream" output manually for the demo to match the Blog Post expectation
        # in a real app, this would be the LLM prompt.
        print("\n--- GENERATED DREAM SEQUENCE (Simulated) ---")
        prompt = f"Write a surreal dream sequence connecting {start_node} to {end_node}. You MUST include these specific bridges: {', '.join(path[1:-1])}."
        print(f"Prompt: \"{prompt}\"")
        print("\nOutput:")
        print("The marble of the Roman Forum dissolves into rushing water. You are standing in an Aqueduct, high above the plains. The water flows with purpose, channelled by stone. Suddenly, the stone becomes transparent lines of light. The water is no longer water, but data. You are observing Flow Control. The logic of the aqueduct—diverting, channeling, pausing—is identical to the `if` statements and `while` loops surrounding you. You realize that to build a civilization or an application, you must master the flow. You wake up typing Python Coding.")
        
    else:
        print("\n[FAILURE] No path found.")

if __name__ == "__main__":
    run_scout_report()
