from typing import TypedDict
from langgraph.graph import StateGraph, END


class AgentState(TypedDict):
    request: str
    decision: str


def analyze_request(state: AgentState):
    user_request = state["request"].lower()

    if "gift" in user_request or "هدية" in user_request or "מתנה" in user_request:
        decision = "gift_request"
    elif "100" in user_request:
        decision = "budget_request"
    else:
        decision = "general_request"

    return {
        "request": state["request"],
        "decision": decision
    }


graph = StateGraph(AgentState)

graph.add_node("analyze_request", analyze_request)

graph.set_entry_point("analyze_request")

graph.add_edge("analyze_request", END)

agent_graph = graph.compile()