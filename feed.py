from fastmcp import FastMCP
import feedparser

mcp = FastMCP(name="FreecodeCamp Feed Searcher")

@mcp.tool()
def fcc_news_search(query: str, max_results: int = 5):
    """
    Search for news articles in the FreecodeCamp RSS feed that match the query.
    Args:
        query (str): The search query to look for in the news articles.
        max_results (int): The maximum number of results to return.
    """
    feed_url = "https://www.freecodecamp.org/news/rss/"
    feed = feedparser.parse(feed_url)
    
    results = []
    for entry in feed.entries:
        if query.lower() in entry.title.lower() or query.lower() in entry.description.lower():
            results.append({"title": entry.title, "link": entry.link, "description": entry.description})

        if len(results) >= max_results:
            break

    return results if results else "No matching articles found."


@mcp.tool()
def fcc_youtube_search(query: str, max_results: int = 5):
    """
    Search for YouTube videos related to FreecodeCamp that match the query.
    Args:
        query (str): The search query to look for in YouTube videos.    
    """

    feed = feedparser.parse(f"https://www.youtube.com/feeds/videos.xml?channel_id=UC8butISFwT-Wl7EV0hUK0BQ")

    results = []
    for entry in feed.entries:
        if query.lower() in entry.title.lower() or query.lower() in entry.description.lower():
            results.append({"title": entry.title, "link": entry.link, "description": entry.description})

        if len(results) >= max_results:
            break

    return results if results else "No matching videos found."


if __name__ == "__main__":
    mcp.run(transport="http")