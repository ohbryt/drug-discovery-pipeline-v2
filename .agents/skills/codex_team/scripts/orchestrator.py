import json
import os
from typing import Dict, Any, List, Callable

class LabState:
    def __init__(self, question: str):
        self.question = question
        self.project = {}
        self.hypotheses = []
        self.evidence = []
        self.experiment_plan = []
        self.stats_plan = {}
        self.translation = {}
        self.regulatory = {}
        self.critiques = []
        self.scores = []
        self.decision = {}
        self.manuscript = {}
        self.open_questions = []

    def to_dict(self):
        return self.__dict__

class Node:
    def __init__(self, name: str, func: Callable):
        self.name = name
        self.func = func

class CustomOrchestrator:
    def __init__(self):
        self.nodes = {}
        self.edges = {}
        self.conditional_edges = {}
        self.entry_point = None

    def add_node(self, name: str, func: Callable):
        self.nodes[name] = func

    def add_edge(self, start: str, end: str):
        self.edges[start] = end

    def add_conditional_edges(self, start: str, condition_func: Callable, mapping: Dict[str, str]):
        self.conditional_edges[start] = (condition_func, mapping)

    def set_entry_point(self, name: str):
        self.entry_point = name

    def run(self, initial_state: LabState):
        current_node = self.entry_point
        state = initial_state
        
        while current_node and current_node != "END":
            print(f"--- Running Node: {current_node} ---")
            # In a real impl, this would call the LLM with the prompt from personas.json
            # and the current state ledger.
            state_update = self.nodes[current_node](state)
            
            # Update state (simulating append reducers)
            for key, value in state_update.items():
                if isinstance(getattr(state, key), list) and isinstance(value, list):
                    setattr(state, key, getattr(state, key) + value)
                else:
                    setattr(state, key, value)

            if current_node in self.conditional_edges:
                cond_func, mapping = self.conditional_edges[current_node]
                route = cond_func(state)
                current_node = mapping.get(route, "END")
            else:
                current_node = self.edges.get(current_node, "END")
        
        return state

def should_loop(state: LabState) -> str:
    verdict = state.decision.get("verdict")
    if verdict == "kill":
        return "end"
    if verdict == "pivot" or state.decision.get("evidence_strength", 0) < 0.6:
        return "loop"
    return "write"

# Example usage/initialization logic
def create_graph():
    orchestrator = CustomOrchestrator()
    
    # Define dummy nodes for structure
    orchestrator.add_node("mechanism", lambda s: {"hypotheses": [{"id": "H1", "causal_graph": "X -> Y"}]})
    orchestrator.add_node("evidence", lambda s: {"evidence": [{"claim": "X causes Y", "support": "Ref [1]"}]})
    orchestrator.add_node("biostats", lambda s: {"stats_plan": {"power": 0.8}})
    orchestrator.add_node("wetlab", lambda s: {"experiment_plan": ["Exp 1"]})
    orchestrator.add_node("clinical", lambda s: {"translation": {"benefit": "Patients with Z"}})
    orchestrator.add_node("regulatory", lambda s: {"regulatory": {"IRB": "Pending"}})
    orchestrator.add_node("devils", lambda s: {"critiques": [{"issue": "Causality unproven"}]})
    orchestrator.add_node("pi_synth", lambda s: {"decision": {"verdict": "write", "evidence_strength": 0.8}})
    orchestrator.add_node("writer", lambda s: {"manuscript": {"aims": "Analyze X -> Y"}})

    orchestrator.set_entry_point("mechanism")
    orchestrator.add_edge("mechanism", "evidence")
    orchestrator.add_edge("evidence", "biostats")
    orchestrator.add_edge("biostats", "wetlab")
    orchestrator.add_edge("wetlab", "clinical")
    orchestrator.add_edge("clinical", "regulatory")
    orchestrator.add_edge("regulatory", "devils")
    orchestrator.add_edge("devils", "pi_synth")
    
    orchestrator.add_conditional_edges(
        "pi_synth",
        should_loop,
        {"loop": "mechanism", "write": "writer", "end": "END"}
    )
    
    return orchestrator
