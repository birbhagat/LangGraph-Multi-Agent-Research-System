
from utils.nodes import create_analysts, human_feedback
from langgraph.graph import START, END, StateGraph
from utils.states import GenerateAnalaystsState
from utils.edges import should_continue
from dotenv import load_dotenv

load_dotenv()

builder = StateGraph(GenerateAnalaystsState)

builder.add_node("create_analysts", create_analysts)
builder.add_node("human_feedback", human_feedback)

builder.add_edge(START, "create_analysts")
builder.add_edge("create_analysts", "human_feedback")

builder.add_conditional_edges(
    "human_feedback",
    should_continue,
    {
        "create_analysts": "create_analysts",
        END: END
    }
)

graph = builder.compile()