#!/usr/bin/env python3
"""Main entry point for the StoneAI Stock application."""

from src.orchestrator.graph import app, GraphState


def main():
    """Main function to run the stock analysis graph."""
    
    # Example: Analyze a stock
    initial_state: GraphState = {
        "messages": [],
        "user_query": "Analyze AAPL stock",
        "symbol": "AAPL",
        "market_data": None,
        "news_sentiment": None,
        "quant_analysis": None,
        "final_analysis": None
    }
    
    print("🚀 Running StoneAI Stock Analysis...\n")
    
    # Run the graph
    result = app.invoke(initial_state)
    
    # Display results
    print("\n✅ Analysis Complete!\n")
    
    if result.get("final_analysis"):
        import json
        print("📊 Final Analysis:")
        print(json.dumps(result["final_analysis"], indent=2))
    else:
        # Display individual components if no final analysis
        if result.get("market_data"):
            print("📊 Market Data:")
            import json
            print(json.dumps(result["market_data"], indent=2))
        
        if result.get("news_sentiment"):
            print("\n📰 News & Sentiment:")
            import json
            print(json.dumps(result["news_sentiment"], indent=2))
        
        if result.get("quant_analysis"):
            print("\n📈 Technical Analysis:")
            import json
            print(json.dumps(result["quant_analysis"], indent=2))


if __name__ == "__main__":
    main()

