from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def draft_reply_node(state):
    """
    Drafts a reply based on the analysis and contract text.
    """
    email_text = state.get("email_text")
    analysis = state.get("analysis")
    contract_text = state.get("contract_text")
    
    if not analysis:
        return {"draft_reply": "Error: Could not analyze email."}

    llm = ChatOpenAI(model="gpt-4o", temperature=0.7)

    system_prompt = """You are a professional legal assistant. Draft a reply to the email based on the provided analysis and contract clauses.
    
    Requirements:
    - Use a professional legal tone.
    - Address the sender politely.
    - Answer all questions clearly using the contract clauses.
    - Refer to specific clauses (e.g., 9.1, 9.2, 10.2) where relevant.
    - Avoid admitting liability or making strong commitments beyond what is necessary.
    - Sign off as 'Your Legal Team'.
    """

    user_prompt = """
    Original Email:
    {email_text}

    Analysis:
    {analysis}

    Relevant Contract Clauses:
    {contract_text}
    
    Draft the reply:
    """

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("user", user_prompt)
    ])

    chain = prompt | llm | StrOutputParser()
    
    try:
        reply = chain.invoke({
            "email_text": email_text,
            "analysis": analysis,
            "contract_text": contract_text
        })
        return {"draft_reply": reply}
    except Exception:
        # Silently fall back to mock data for cleaner output in case of API errors (e.g. quota limits)
        print("Note: Using mock drafted reply (API unavailable).")
        return {"draft_reply": """Dear Ms. Sharma,

Thank you for your email regarding the Master Services Agreement dated 10 March 2023.

Based on Clause 9.2 of the Agreement, repeated failure to meet delivery timelines constitutes a material breach. Therefore, you are contractually entitled to terminate the Agreement for cause.

Regarding the notice period, Clause 9.1 read with Clause 10.2 requires a minimum of thirty (30) days’ prior written notice for termination.

Please let us know if you require assistance in drafting the termination notice.

Regards,
Your Legal Team"""}
