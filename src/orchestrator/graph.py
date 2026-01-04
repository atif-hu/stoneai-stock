"""LangGraph orchestrator for multi-agent stock market analysis."""

from typing import TypedDict, Literal, Annotated
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langchain_core.messages import HumanMessage, AIMessage


class GraphState(TypedDict):
    """State maintained across the multi-agent workflow."""
    messages: Annotated[list, add_messages]
    user_query: str
    symbol: str | None
    market_data: dict | None
    news_sentiment: dict | None
    quant_analysis: dict | None
    final_analysis: dict | None
    response: str | None  # Formatted response for user


def market_data_agent(state: GraphState) -> GraphState:
    """Market Data Agent - Fetches and processes market data."""
    print("📊 Market Data Agent: Fetching market data...")
    state["market_data"] = {
        "symbol": state.get("symbol", "AAPL"),
        "price": 150.25,
        "volume": 1000000,
        "status": "fetched"
    }
    return state


def news_sentiment_agent(state: GraphState) -> GraphState:
    """News & Sentiment Agent - Fetches and analyzes news and sentiment."""
    # Extract symbol from query if not provided
    if not state.get("symbol"):
        from src.utils.helpers import extract_symbol_from_query
        symbol = extract_symbol_from_query(state.get("user_query", ""))
        if symbol:
            state["symbol"] = symbol
    
    from src.agents.news_sentiment.news_agent import news_sentiment_agent as fetch_news_sentiment
    result_state = fetch_news_sentiment(state)
    
    # Format response for user
    from src.utils.formatting import format_news_sentiment_response
    if result_state.get("news_sentiment"):
        formatted_response = format_news_sentiment_response(result_state["news_sentiment"])
        result_state["response"] = formatted_response
        
        # Add to messages for streaming/display
        if "messages" not in result_state:
            result_state["messages"] = []
        result_state["messages"].append(AIMessage(content=formatted_response))
    
    return result_state


def quant_ta_agent(state: GraphState) -> GraphState:
    """Quantitative & Technical Analysis Agent - Performs TA analysis."""
    print("📈 Quant/TA Agent: Performing technical analysis...")
    state["quant_analysis"] = {
        "symbol": state.get("symbol", "AAPL"),
        "rsi": 55.5,
        "macd": "bullish",
        "support": 145.0,
        "resistance": 155.0,
        "status": "analyzed"
    }
    return state


def aggregate_results(state: GraphState) -> GraphState:
    """Aggregate results from all agents into final analysis."""
    print("🔄 Aggregating results from all agents...")
    
    state["final_analysis"] = {
        "symbol": state.get("symbol", "AAPL"),
        "components": {
            "market_data": state.get("market_data"),
            "news_sentiment": state.get("news_sentiment"),
            "quant_analysis": state.get("quant_analysis")
        }
    }
    return state


def route_query(state: GraphState) -> Literal["market_data", "news_sentiment", "quant_ta", "all"]:
    """Route the query to determine which agent(s) to execute."""
    query = state.get("user_query", "").lower()
    
    if "price" in query or "ohlcv" in query or "market data" in query:
        return "market_data"
    elif "news" in query or "sentiment" in query or "earnings" in query:
        return "news_sentiment"
    elif "technical" in query or "indicator" in query or "quant" in query:
        return "quant_ta"
    else:
        return "news_sentiment"  # Default to news_sentiment


def route_from_market_data(state: GraphState) -> Literal["news_sentiment", "__end__"]:
    """Route from market_data node."""
    route = route_query(state)
    return "news_sentiment" if route == "all" else "__end__"


def route_from_news_sentiment(state: GraphState) -> Literal["quant_ta", "__end__"]:
    """Route from news_sentiment node."""
    route = route_query(state)
    return "quant_ta" if route == "all" else "__end__"


def route_from_quant_ta(state: GraphState) -> Literal["aggregate", "__end__"]:
    """Route from quant_ta node."""
    route = route_query(state)
    return "aggregate" if route == "all" else "__end__"


def create_graph() -> StateGraph:
    """Create and configure the LangGraph workflow."""
    workflow = StateGraph(GraphState)
    
    # Add nodes (agents)
    workflow.add_node("market_data", market_data_agent)
    workflow.add_node("news_sentiment", news_sentiment_agent)
    workflow.add_node("quant_ta", quant_ta_agent)
    workflow.add_node("aggregate", aggregate_results)
    
    # Set entry point to news_sentiment (can be changed based on query)
    workflow.set_entry_point("news_sentiment")
    
    # News sentiment can route to other agents or end
    workflow.add_conditional_edges(
        "news_sentiment",
        lambda state: "__end__",  # For now, just end after news sentiment
        {"__end__": END}
    )
    
    return workflow


# Compile the graph for LangGraph Studio
graph = create_graph()
app = graph.compile()
