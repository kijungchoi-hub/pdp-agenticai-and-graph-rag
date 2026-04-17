import argparse
import importlib.util
import json
import os
import re
import sys
from pathlib import Path
from typing import Literal

import certifi
import truststore

from langchain.tools import tool
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, AnyMessage, HumanMessage, SystemMessage, ToolMessage
from langgraph.graph import END, START, StateGraph
from typing_extensions import Annotated, TypedDict

import operator


# Step 1: Define tools and model

os.environ.setdefault("SSL_CERT_FILE", certifi.where())
os.environ.setdefault("REQUESTS_CA_BUNDLE", certifi.where())
truststore.inject_into_ssl()

REPO_ROOT = Path(__file__).resolve().parents[5]
RETRIEVERS_PATH = REPO_ROOT / "study" / "phase-2-rag-graphrag" / "practice" / "retrievers.py"


def load_phase2_retrievers():
    spec = importlib.util.spec_from_file_location("phase2_retrievers", RETRIEVERS_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load retrievers from {RETRIEVERS_PATH}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


phase2_retrievers = load_phase2_retrievers()


def get_default_model() -> str:
    # Prefer Anthropic when available, otherwise fall back to OpenAI.
    if os.getenv("ANTHROPIC_API_KEY"):
        return "anthropic:claude-sonnet-4-5-20250929"
    if os.getenv("OPENAI_API_KEY"):
        return "openai:gpt-4o-mini"
    raise RuntimeError(
        "Set ANTHROPIC_API_KEY or OPENAI_API_KEY before running this example."
    )


# Define tools
@tool
def multiply(a: int, b: int) -> int:
    """Multiply `a` and `b`.

    Args:
        a: First int
        b: Second int
    """
    return a * b


@tool
def add(a: int, b: int) -> int:
    """Adds `a` and `b`.

    Args:
        a: First int
        b: Second int
    """
    return a + b


@tool
def divide(a: int, b: int) -> float:
    """Divide `a` and `b`.

    Args:
        a: First int
        b: Second int
    """
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


@tool
def vector_search(query: str) -> str:
    """Search project study documents with the Phase 2 Vector Retriever.

    Args:
        query: Search query.
    """
    return json.dumps(
        phase2_retrievers.vector_retriever(query, top_k=3),
        ensure_ascii=False,
    )


@tool
def graph_search(query: str) -> str:
    """Search project concept relationships with the Phase 2 Graph Retriever.

    Args:
        query: Relationship-heavy search query.
    """
    return json.dumps(
        phase2_retrievers.graph_retriever(query, max_hops=2),
        ensure_ascii=False,
    )


@tool
def hybrid_search(query: str) -> str:
    """Search project documents and graph relationships together.

    Args:
        query: Search query that needs both text evidence and graph paths.
    """
    return json.dumps(
        phase2_retrievers.hybrid_retriever(query, top_k=3),
        ensure_ascii=False,
    )


# Augment the LLM with tools
tools = [add, multiply, divide, vector_search, graph_search, hybrid_search]
# Resolve tool calls by name after the model selects one.
tools_by_name = {tool.name: tool for tool in tools}


def get_model_with_tools():
    model = init_chat_model(
        get_default_model(),
        temperature=0,
    )
    return model.bind_tools(tools)

# Step 2: Define state


class MessagesState(TypedDict):
    # LangGraph appends each node's returned messages to this list.
    messages: Annotated[list[AnyMessage], operator.add]
    llm_calls: int

# Step 3: Define model node


def local_tool_call(content: str) -> dict:
    numbers = [int(value) for value in re.findall(r"-?\d+", content)]
    lower_content = content.lower()

    if "hybrid" in lower_content or "종합" in lower_content:
        return {
            "name": "hybrid_search",
            "args": {"query": content},
            "id": "local-hybrid-search",
            "type": "tool_call",
        }
    if "graph" in lower_content or "관계" in lower_content or "의존" in lower_content:
        return {
            "name": "graph_search",
            "args": {"query": content},
            "id": "local-graph-search",
            "type": "tool_call",
        }
    if "vector" in lower_content or "검색" in lower_content or "retriever" in lower_content:
        return {
            "name": "vector_search",
            "args": {"query": content},
            "id": "local-vector-search",
            "type": "tool_call",
        }
    if "divide" in lower_content or "/" in lower_content:
        name = "divide"
    elif "multiply" in lower_content or "times" in lower_content or "*" in lower_content:
        name = "multiply"
    else:
        name = "add"

    a = numbers[0] if len(numbers) >= 1 else 0
    b = numbers[1] if len(numbers) >= 2 else 0
    return {
        "name": name,
        "args": {"a": a, "b": b},
        "id": f"local-{name}-{a}-{b}",
        "type": "tool_call",
    }


def llm_call(state: dict):
    """LLM decides whether to call a tool or not"""

    if os.getenv("LOCAL_AGENT_TEST") == "1":
        messages = state["messages"]
        if isinstance(messages[-1], ToolMessage):
            return {
                "messages": [AIMessage(content=f"The answer is {messages[-1].content}.")],
                "llm_calls": state.get('llm_calls', 0) + 1
            }
        human_message = next(
            message for message in reversed(messages) if isinstance(message, HumanMessage)
        )
        return {
            "messages": [
                AIMessage(
                    content="",
                    tool_calls=[local_tool_call(human_message.content)],
                )
            ],
            "llm_calls": state.get('llm_calls', 0) + 1
        }

    return {
        "messages": [
            # The model sees the full conversation so it can either answer
            # directly or emit a structured tool call.
            get_model_with_tools().invoke(
                [
                    SystemMessage(
                        content=(
                            "You are a helpful assistant. Use arithmetic tools for math. "
                            "Use vector_search for definition or document lookup questions, "
                            "graph_search for relationship or dependency questions, and "
                            "hybrid_search when both text evidence and graph paths are needed."
                        )
                    )
                ]
                + state["messages"]
            )
        ],
        "llm_calls": state.get('llm_calls', 0) + 1
    }


def tool_node(state: dict):
    """Performs the tool call"""

    result = []
    # The last AI message can request one or more tool invocations.
    for tool_call in state["messages"][-1].tool_calls:
        tool = tools_by_name[tool_call["name"]]
        try:
            observation = tool.invoke(tool_call["args"])
        except Exception as exc:
            observation = f"Tool error: {exc}"
        # Tool results are wrapped as ToolMessage so the next LLM call can
        # continue the loop with the observation in context.
        result.append(ToolMessage(content=str(observation), tool_call_id=tool_call["id"]))
    return {"messages": result}

# Step 5: Define logic to determine whether to end

# Conditional edge function to route to the tool node or end based upon whether the LLM made a tool call
def should_continue(state: MessagesState) -> Literal["tool_node", END]:
    """Decide if we should continue the loop or stop based upon whether the LLM made a tool call"""

    messages = state["messages"]
    last_message = messages[-1]

    # Route to the tool node when the model requested a tool.
    if last_message.tool_calls:
        return "tool_node"

    # Otherwise the model already produced the final answer.
    return END

# Step 6: Build agent

# Build workflow
agent_builder = StateGraph(MessagesState)

# Add nodes
agent_builder.add_node("llm_call", llm_call)
agent_builder.add_node("tool_node", tool_node)

# Add edges to connect nodes
agent_builder.add_edge(START, "llm_call")
agent_builder.add_conditional_edges(
    "llm_call",
    should_continue,
    ["tool_node", END]
)
agent_builder.add_edge("tool_node", "llm_call")

# Compile the agent
agent = agent_builder.compile()


from IPython.display import Image, display

# Show the agent only when explicitly enabled. The default renderer uses a
# remote Mermaid service, which breaks in restricted or offline environments.
if os.getenv("SHOW_AGENT_GRAPH") == "1":
    display(Image(agent.get_graph(xray=True).draw_mermaid_png()))

# Invoke
SAMPLE_QUERIES = [
    "Add 3 and 4.",
    "Multiply 6 and 7.",
    "Divide 10 by 2.",
    "Add -5 and 12.",
    "Divide 8 by 0.",
    "Vector 검색으로 Agent와 일반 LLM 앱의 차이를 찾아줘.",
    "Graph 관계로 Phase 4 PoC가 어떤 Retriever에 의존하는지 찾아줘.",
    "Hybrid 검색으로 Tool Calling과 Retriever 연결을 찾아줘.",
]


def run_query(query: str) -> None:
    print(f"\n### Query: {query}")
    messages = agent.invoke({"messages": [HumanMessage(content=query)]})
    for message in messages["messages"]:
        message.pretty_print()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run the Phase 1 LangGraph tool-using agent."
    )
    parser.add_argument(
        "query",
        nargs="*",
        help="A single arithmetic query. When omitted, --samples is used.",
    )
    parser.add_argument(
        "--samples",
        action="store_true",
        help="Run the built-in five sample queries.",
    )
    parser.add_argument(
        "--local",
        action="store_true",
        help="Use the deterministic local model stub instead of an external LLM API.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.local:
        os.environ["LOCAL_AGENT_TEST"] = "1"

    queries = SAMPLE_QUERIES if args.samples or not args.query else [" ".join(args.query)]
    for query in queries:
        run_query(query)


if __name__ == "__main__":
    main()
