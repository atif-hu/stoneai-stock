#!/usr/bin/env python3
"""
Optional test script to demonstrate LangSmith tracing.

NOTE: This script is NOT required! Tracing works automatically with ANY Python file 
that uses your graph. This is just a convenience script for testing.
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.orchestrator.graph import app, GraphState


def main():
    """Test the graph with tracing enabled."""
    
    print("🔍 Testing LangGraph with LangSmith Tracing...\n")
    print("💡 NOTE: This script is optional - tracing works automatically with any Python file!\n")
    
    # Create initial state
    initial_state: GraphState = {
        "messages": [],
        "user_query": "Analyze AAPL stock",
        "symbol": "AAPL",
        "market_data": None,
        "news_sentiment": None,
        "quant_analysis": None,
        "final_analysis": None
    }
    
    print("📤 Invoking graph (traces will be sent to LangSmith automatically)...\n")
    
    try:
        # Run the graph - traces are automatically sent to LangSmith if env vars are set
        result = app.invoke(initial_state)
        
        print("✅ Graph execution completed!")
        print("\n📊 Final Analysis:")
        if result.get("final_analysis"):
            import json
            print(json.dumps(result["final_analysis"], indent=2))
        
        print("\n💡 Check your LangSmith dashboard to see the traces:")
        print("   https://smith.langchain.com/")
        print("\n✨ You can use your graph from ANY Python file - tracing works automatically!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
