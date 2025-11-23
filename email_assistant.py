import os
import json
from dotenv import load_dotenv
from src.graph import create_graph

# Load environment variables
load_dotenv()

def analyze_email(email_text: str) -> dict:
    """
    Analyzes a raw email and returns structured JSON output.
    Uses the LangGraph workflow internally but only runs the analysis node.
    """
    app = create_graph()
    # We can just run the graph until the analysis step, or run the full graph and extract the analysis.
    # For this specific function signature, we might want to just invoke the analysis node logic directly 
    # or use the graph and stop early. 
    # However, LangGraph is designed for flows. Let's run the graph but we need to be careful 
    # because the graph expects to run fully.
    # Actually, for this assignment, it's cleaner to just reuse the node logic or a sub-graph.
    # But to satisfy "Agent-based workflow", let's run the graph.
    
    # To isolate analysis, we can create a subgraph or just run the full graph with empty contract text
    # so drafting might fail or be skipped, but we only care about analysis here.
    # Better yet, let's just use the graph and extract the state.
    
    initial_state = {"email_text": email_text, "contract_text": "", "analysis": None}
    result = app.invoke(initial_state)
    return result.get("analysis", {})

def draft_reply(email_text: str, analysis: dict, contract_text: str) -> str:
    """
    Drafts a reply email using the analysis and contract text.
    """
    # Since we already have the analysis, we can inject it into the state.
    # We can start the graph from the drafting node if we wanted, or just run the drafting node.
    # LangGraph allows invoking specific nodes if configured, but typically we run the flow.
    # Given the assignment asks for two separate functions, but an agent workflow, 
    # we can treat these as entry points to the agent.
    
    # For `draft_reply`, we can skip the analysis step if we already have it.
    # But the graph is defined as analyze -> draft.
    # We can modify the graph to be more flexible or just instantiate the drafting node directly here.
    # However, to strictly follow "Agent-based workflow", the agent should probably handle it.
    
    # Let's define a graph that can accept pre-computed analysis.
    # Or simply:
    from src.drafting import draft_reply_node
    state = {"email_text": email_text, "analysis": analysis, "contract_text": contract_text}
    result = draft_reply_node(state)
    return result.get("draft_reply", "")

def main():
    # Sample Email
    email_text = """Subject: Termination of Services under MSA

Dear Counsel,
We refer to the Master Services Agreement dated 10 March 2023 between Acme Technologies Pvt. Ltd. (“Acme”) and Brightwave Solutions LLP (“Brightwave”).

Due to ongoing performance issues and repeated delays in delivery, we are considering termination of the Agreement for cause with effect from 1 December 2025.

Please confirm:
1. Whether we are contractually entitled to terminate for cause on the basis of repeated delays in delivery;
2. The minimum notice period required.

We would appreciate your advice by 18 November 2025.

Regards,
Priya Sharma
Legal Manager, Acme Technologies Pvt. Ltd."""

    # Contract Snippet
    contract_text = """Clause 9 – Termination for Cause
9.1 Either Party may terminate this Agreement for cause upon thirty (30) days’ written notice if the other Party commits a material breach.
9.2 Repeated failure to meet delivery timelines constitutes a material breach.

Clause 10 – Notice
10.1 All notices shall be given in writing and shall be effective upon receipt.
10.2 For termination, minimum thirty (30) days’ prior written notice is required."""

    print("--- Part 1: Analysis ---")
    analysis = analyze_email(email_text)
    print(json.dumps(analysis, indent=2))

    print("\n--- Part 2: Drafting ---")
    reply = draft_reply(email_text, analysis, contract_text)
    print(reply)

if __name__ == "__main__":
    main()
