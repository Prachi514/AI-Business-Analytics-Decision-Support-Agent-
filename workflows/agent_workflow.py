
from typing import TypedDict, Any

from langgraph.graph import StateGraph, START, END

from services.llm_service import get_response

from agents.sql_agent import run_sql_agent
from agents.analytics_agent import run_analytics_agent
from agents.decision_agent import run_decision_agent
from agents.rag_agent import run_rag_agent


# Define the shared workflow state
class AgentState(TypedDict, total=False):

    question: str
    intent: str
    agent: str
    result: dict[str, Any]
    error: str


# Node 1: Classify user intention
def classify_intent(state: AgentState):

    question = state["question"]

    prompt = f"""
You are an intelligent router for BizIntel AI.

Classify the user's question into exactly
one of the following categories:

SQL:
Questions requesting specific numbers,
records, totals, rankings or business metrics.

ANALYTICS:
Questions requesting business analysis,
comparisons, trends, insights or explanations.

DECISION:
Questions requesting recommendations,
strategies, improvements or action plans.

RAG:
Questions about company policies,
business documents, rules or guidelines.

UNSUPPORTED:
Questions unrelated to the available
business data or business documents.

Examples:

What is the total revenue?
SQL

Show the top 5 products by sales.
SQL

Analyze sales performance by region.
ANALYTICS

Why is furniture profitability low?
ANALYTICS

How can we improve profitability?
DECISION

What strategies can increase sales?
DECISION

What is the company discount policy?
RAG

Do discounts above 20% require approval?
RAG

What is the capital of France?
UNSUPPORTED

Return only one category name.
Do not return explanations.

User question:
{question}
"""

    try:

        intent = get_response(prompt).strip().upper()

        valid_intents = [
            "SQL",
            "ANALYTICS",
            "DECISION",
            "RAG",
            "UNSUPPORTED"
        ]

        if intent not in valid_intents:
            intent = "UNSUPPORTED"

        return {"intent": intent}

    except Exception as e:

        return {
            "intent": "UNSUPPORTED",
            "error": str(e)
        }


# Conditional routing function
def route_question(state: AgentState):

    return state["intent"]


# Node 2: SQL Agent
def sql_node(state: AgentState):

    result = run_sql_agent(
        state["question"]
    )

    return {
        "agent": "SQL Agent",
        "result": result
    }


# Node 3: Business Analytics Agent
def analytics_node(state: AgentState):

    result = run_analytics_agent(
        state["question"]
    )

    return {
        "agent": "Business Analytics Agent",
        "result": result
    }


# Node 4: Decision Support Agent
def decision_node(state: AgentState):

    result = run_decision_agent(
        state["question"]
    )

    return {
        "agent": "Decision Support Agent",
        "result": result
    }


# Node 5: RAG Agent
def rag_node(state: AgentState):

    result = run_rag_agent(
        state["question"]
    )

    return {
        "agent": "RAG Agent",
        "result": result
    }


# Node 6: Unsupported questions
def unsupported_node(state: AgentState):

    return {
        "agent": "Unsupported",
        "result": {
            "success": False,
            "error": state.get(
                "error",
                "Please ask a question related to "
                "business data or company policies."
            )
        }
    }


# Build the LangGraph workflow
def build_workflow():

    workflow = StateGraph(AgentState)

    # Register all nodes
    workflow.add_node(
        "router",
        classify_intent
    )

    workflow.add_node(
        "sql",
        sql_node
    )

    workflow.add_node(
        "analytics",
        analytics_node
    )

    workflow.add_node(
        "decision",
        decision_node
    )

    workflow.add_node(
        "rag",
        rag_node
    )

    workflow.add_node(
        "unsupported",
        unsupported_node
    )

    # Starting point
    workflow.add_edge(
        START,
        "router"
    )

    # Conditional routing
    workflow.add_conditional_edges(
        "router",
        route_question,
        {
            "SQL": "sql",
            "ANALYTICS": "analytics",
            "DECISION": "decision",
            "RAG": "rag",
            "UNSUPPORTED": "unsupported"
        }
    )

    # Ending points
    workflow.add_edge("sql", END)
    workflow.add_edge("analytics", END)
    workflow.add_edge("decision", END)
    workflow.add_edge("rag", END)
    workflow.add_edge("unsupported", END)

    return workflow.compile()


# Compile the graph
app = build_workflow()


# Main workflow function
def run_workflow(question):

    return app.invoke({
        "question": question
    })


# Test the complete multi-agent system
if __name__ == "__main__":

    print("\nBizIntel AI - Multi-Agent System")
    print("=" * 50)

    while True:

        question = input(
            "\nAsk your business question: "
        ).strip()

        if question.lower() in ["exit", "quit"]:

            print("BizIntel AI stopped.")
            break

        if not question:
            continue

        response = run_workflow(question)

        print("\nDetected Intent:")
        print(response["intent"])

        print("\nSelected Agent:")
        print(response["agent"])

        result = response["result"]

        if not result["success"]:

            print("\nError:")
            print(result["error"])
            continue

        if "analysis_question" in result:

            print("\nAnalytical Question:")
            print(result["analysis_question"])

        if "sql" in result:

            print("\nGenerated SQL:")
            print(result["sql"])

        if "data" in result:

            print("\nBusiness Data:")
            print(
                result["data"].head(20).to_string(
                    index=False
                )
            )

        if "insights" in result:

            print("\nBusiness Insights:")
            print(result["insights"])

        if "decisions" in result:

            print("\nStrategic Recommendations:")
            print(result["decisions"])

        if "answer" in result:

            print("\nAI Answer:")
            print(result["answer"])

        if "sources" in result:

            print("\nRetrieved Sources:")

            for source in result["sources"]:
                print("-", source)
