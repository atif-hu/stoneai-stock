"""News Sentiment Agent - Fetches and analyzes stock news and sentiment."""

import requests
import re
from typing import Dict, List, Optional
from datetime import datetime, timedelta
from urllib.parse import quote


def fetch_stock_news(symbol: str, max_articles: int = 10) -> List[Dict]:
    """Fetch news articles for a stock symbol from the web.
    
    Args:
        symbol: Stock symbol (e.g., 'AAPL')
        max_articles: Maximum number of articles to fetch
    
    Returns:
        List of news articles with title, description, url, and published date
    """
    articles = []
    
    try:
        # Use Google News RSS feed for stock news
        # Format: https://news.google.com/rss/search?q={query}&hl=en-US&gl=US&ceid=US:en
        query = f"{symbol} stock"
        encoded_query = quote(query)
        
        # Try Google News RSS
        rss_url = f"https://news.google.com/rss/search?q={encoded_query}&hl=en-US&gl=US&ceid=US:en"
        
        response = requests.get(rss_url, timeout=10, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
        if response.status_code == 200:
            # Parse RSS feed (simple XML parsing)
            content = response.text
            items = re.findall(r'<item>(.*?)</item>', content, re.DOTALL)
            
            for item in items[:max_articles]:
                title_match = re.search(r'<title>(.*?)</title>', item, re.DOTALL)
                link_match = re.search(r'<link>(.*?)</link>', item)
                pub_date_match = re.search(r'<pubDate>(.*?)</pubDate>', item)
                desc_match = re.search(r'<description>(.*?)</description>', item, re.DOTALL)
                
                if title_match:
                    title = re.sub(r'<.*?>', '', title_match.group(1)).strip()
                    link = link_match.group(1).strip() if link_match else ""
                    pub_date = pub_date_match.group(1).strip() if pub_date_match else ""
                    description = re.sub(r'<.*?>', '', desc_match.group(1)).strip() if desc_match else ""
                    
                    articles.append({
                        "title": title,
                        "description": description,
                        "url": link,
                        "published_date": pub_date
                    })
        
    except Exception as e:
        print(f"⚠️  Error fetching news from RSS: {e}")
        # Fallback: Return mock data for now
        articles = [
            {
                "title": f"{symbol} stock shows strong performance",
                "description": f"Analysis of {symbol} stock performance and market trends",
                "url": f"https://example.com/news/{symbol.lower()}",
                "published_date": datetime.now().strftime("%a, %d %b %Y %H:%M:%S %Z")
            }
        ]
    
    return articles


def analyze_sentiment(text: str) -> float:
    """Simple sentiment analysis.
    
    Args:
        text: Text to analyze
    
    Returns:
        Sentiment score between -1 (negative) and 1 (positive)
    """
    if not text:
        return 0.0
    
    text_lower = text.lower()
    
    # Simple keyword-based sentiment (can be replaced with proper NLP model)
    positive_words = ['up', 'rise', 'gains', 'surge', 'rally', 'bullish', 'growth', 
                      'strong', 'positive', 'outperform', 'buy', 'outlook', 'beat']
    negative_words = ['down', 'fall', 'drop', 'decline', 'bearish', 'loss', 'weak',
                      'negative', 'underperform', 'sell', 'miss', 'concern']
    
    positive_count = sum(1 for word in positive_words if word in text_lower)
    negative_count = sum(1 for word in negative_words if word in text_lower)
    
    total = positive_count + negative_count
    if total == 0:
        return 0.0
    
    # Normalize to -1 to 1 range
    sentiment = (positive_count - negative_count) / max(total, 1)
    return round(sentiment, 3)


def news_sentiment_agent(state: Dict) -> Dict:
    """News & Sentiment Agent - Fetches stock news and analyzes sentiment.
    
    Args:
        state: Current graph state
    
    Returns:
        Updated state with news_sentiment data
    """
    symbol = state.get("symbol", "AAPL")
    
    print(f"📰 News & Sentiment Agent: Fetching news for {symbol}...")
    
    # Fetch news articles
    articles = fetch_stock_news(symbol, max_articles=10)
    
    # Analyze sentiment for each article
    sentiments = []
    for article in articles:
        text = f"{article.get('title', '')} {article.get('description', '')}"
        sentiment_score = analyze_sentiment(text)
        sentiments.append({
            **article,
            "sentiment_score": sentiment_score
        })
    
    # Calculate overall sentiment
    if sentiments:
        overall_sentiment = sum(s["sentiment_score"] for s in sentiments) / len(sentiments)
    else:
        overall_sentiment = 0.0
    
    # Determine sentiment label
    if overall_sentiment > 0.3:
        sentiment_label = "positive"
    elif overall_sentiment < -0.3:
        sentiment_label = "negative"
    else:
        sentiment_label = "neutral"
    
    state["news_sentiment"] = {
        "symbol": symbol,
        "articles": sentiments[:5],  # Keep top 5 articles
        "total_articles": len(sentiments),
        "overall_sentiment": round(overall_sentiment, 3),
        "sentiment_label": sentiment_label,
        "fetched_at": datetime.now().isoformat(),
        "status": "analyzed"
    }
    
    print(f"✅ Analyzed {len(sentiments)} articles - Overall sentiment: {sentiment_label} ({overall_sentiment:.3f})")
    
    return state

