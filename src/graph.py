from langgraph.graph import StateGraph, END
from src.state import AgentState
from src.analysis import analyze_email_node
from src.drafting import draft_reply_node

def create_graph():
    """
    Creates the LangGraph workflow for the email assistant.
    """
    workflow = StateGraph(AgentState)

    # Add nodes
    workflow.add_node("analyze_email", analyze_email_node)
    workflow.add_node("draft_reply", draft_reply_node)

    # Define edges
    workflow.set_entry_point("analyze_email")
    workflow.add_edge("analyze_email", "draft_reply")
    workflow.add_edge("draft_reply", END)

    # Compile the graph
    app = workflow.compile()
    return app
