from typing import TypedDict, Optional, List, Dict, Any

class AgentState(TypedDict):
    email_text: str
    analysis: Optional[Dict[str, Any]]
    contract_text: Optional[str]
    draft_reply: Optional[str]
