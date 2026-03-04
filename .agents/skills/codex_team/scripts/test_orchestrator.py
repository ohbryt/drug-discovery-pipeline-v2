from orchestrator import create_graph, LabState

def test_codex_team_flow():
    print("Initializing LabState...")
    state = LabState(question="Mechanistic link between IR and AD")
    
    print("Creating Orchestrator Graph...")
    orchestrator = create_graph()
    
    print("Running Orchestration...")
    final_state = orchestrator.run(state)
    
    print("\n--- Final State Validation ---")
    print(f"Question: {final_state.question}")
    print(f"Hypotheses Count: {len(final_state.hypotheses)}")
    print(f"Evidence Count: {len(final_state.evidence)}")
    print(f"Decision Verdict: {final_state.decision.get('verdict')}")
    print(f"Manuscript Aims: {final_state.manuscript.get('aims')}")
    
    assert len(final_state.hypotheses) > 0
    assert final_state.decision.get("verdict") == "write"
    print("\nVerification Successful!")

if __name__ == "__main__":
    test_codex_team_flow()
