"""Formatting utilities for displaying responses to users."""

import html
import re
from typing import Dict, List, Any


def clean_html(text: str) -> str:
    """Clean HTML entities and tags from text."""
    if not text:
        return ""
    
    # Decode HTML entities
    text = html.unescape(text)
    
    # Remove HTML tags
    text = re.sub(r'<[^>]+>', '', text)
    
    # Clean up extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text


def format_news_sentiment_response(news_data: Dict) -> str:
    """Format news sentiment data into a user-friendly response.
    
    Args:
        news_data: Dictionary containing news sentiment analysis results
    
    Returns:
        Formatted string response
    """
    if not news_data:
        return "No news sentiment data available."
    
    symbol = news_data.get("symbol", "Unknown")
    sentiment_label = news_data.get("sentiment_label", "neutral")
    overall_sentiment = news_data.get("overall_sentiment", 0.0)
    total_articles = news_data.get("total_articles", 0)
    articles = news_data.get("articles", [])
    
    # Create header
    response = f"📰 **News Sentiment Analysis for {symbol}**\n\n"
    
    # Overall sentiment summary
    sentiment_emoji = {
        "positive": "📈",
        "negative": "📉",
        "neutral": "➡️"
    }
    emoji = sentiment_emoji.get(sentiment_label, "➡️")
    
    response += f"{emoji} **Overall Sentiment**: {sentiment_label.capitalize()} ({overall_sentiment:.2f})\n"
    response += f"📊 **Articles Analyzed**: {total_articles}\n\n"
    
    # Sentiment explanation
    if overall_sentiment > 0.3:
        response += "✅ The overall sentiment is **positive**, indicating favorable news coverage.\n\n"
    elif overall_sentiment < -0.3:
        response += "⚠️ The overall sentiment is **negative**, indicating unfavorable news coverage.\n\n"
    else:
        response += "➡️ The overall sentiment is **neutral**, with mixed news coverage.\n\n"
    
    # Top articles
    if articles:
        response += "**Recent News Articles:**\n\n"
        for i, article in enumerate(articles[:5], 1):
            title = clean_html(article.get("title", "No title"))
            description = clean_html(article.get("description", ""))
            sentiment_score = article.get("sentiment_score", 0.0)
            url = article.get("url", "")
            published_date = article.get("published_date", "")
            
            # Format date
            try:
                from datetime import datetime
                if published_date:
                    pub_date = datetime.strptime(published_date.split(" GMT")[0], "%a, %d %b %Y %H:%M:%S")
                    date_str = pub_date.strftime("%B %d, %Y")
                else:
                    date_str = "Unknown date"
            except:
                date_str = published_date if published_date else "Unknown date"
            
            # Sentiment indicator
            if sentiment_score > 0.3:
                sentiment_icon = "👍"
            elif sentiment_score < -0.3:
                sentiment_icon = "👎"
            else:
                sentiment_icon = "➡️"
            
            response += f"{i}. {sentiment_icon} **{title}**\n"
            if description and len(description) > 100:
                response += f"   {description[:100]}...\n"
            elif description:
                response += f"   {description}\n"
            response += f"   📅 {date_str}\n"
            if url:
                response += f"   🔗 [Read more]({url})\n"
            response += "\n"
    
    return response


def format_error_response(error_message: str) -> str:
    """Format an error message for display."""
    return f"❌ **Error**: {error_message}\n\nPlease try again or check your query."


def format_summary_response(state: Dict) -> str:
    """Format a summary response from the graph state.
    
    Args:
        state: Final graph state
    
    Returns:
        Formatted response string
    """
    response_parts = []
    
    # News sentiment
    if state.get("news_sentiment"):
        response_parts.append(format_news_sentiment_response(state["news_sentiment"]))
    
    # Market data (if available)
    if state.get("market_data"):
        market_data = state["market_data"]
        symbol = market_data.get("symbol", "Unknown")
        price = market_data.get("price")
        if price:
            response_parts.append(f"💵 **Current Price**: ${price:.2f}\n")
    
    # Final analysis (if available)
    if state.get("final_analysis"):
        response_parts.append("\n✅ Analysis complete!\n")
    
    return "\n\n".join(response_parts) if response_parts else "No data available."

