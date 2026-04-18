# agent/web_search_agent.py

import requests
from bs4 import BeautifulSoup
from agent.llm import LLMClient
from agent.logger import get_logger
logger = get_logger(__name__)
from urllib.parse import urlparse, parse_qs
from urllib.parse import urlparse, parse_qs

def clean_link(link):
    try:
        parsed = urlparse(link)
        if "duckduckgo.com" in parsed.netloc:
            return parse_qs(parsed.query).get("uddg", [link])[0]
        return link
    except:
        return link
class WebSearchAgent:
    def __init__(self):
        self.llm = LLMClient()

    def search(self, query):
        url = f"https://html.duckduckgo.com/html/?q={query}"
        headers = {"User-Agent": "Mozilla/5.0"}

        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")

        results = []
        links = []

        for a in soup.find_all("a", class_="result__a", limit=5):
            title = a.get_text()
            link = a["href"]

            results.append(title)
            links.append(clean_link(link))

        logger.info(f"Search results fetched: {len(results)}")

        return results, links

    def answer(self, query):
        logger.info("Generating answer using LLM")
        results, links = self.search(query)

        if not results:
            return {
                "answer": "No relevant results found.",
                "sources": []
            }

        context = "\n".join(results)

        prompt = f"""
You are an AI assistant.

Use the following search results to answer the question.

Search Results:
{context}

Question:
{query}

Instructions:
- Give a clear, factual answer
- Do not hallucinate
- Keep it concise
- If not found, say "Not found in provided data."
"""

        answer = self.llm.generate(prompt)

        return {
            "answer": answer,
            "sources": links
        }
    