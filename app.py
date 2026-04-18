# app.py

from agent.llm import LLMClient
from agent.pdf_agent import PDFAgent
from agent.web_search_agent import WebSearchAgent
from agent.logger import get_logger
logger = get_logger(__name__)

def run_llm_demo():
    llm = LLMClient()
    response = llm.generate("Explain AI in 2 lines")
    print("\n--- LLM DEMO ---")
    print(response)


def run_pdf_agent():
    pdf_agent = PDFAgent()

    logger.info("Starting PDF agent")
    print(pdf_agent.load_pdf("data/sample.pdf"))

    print("\n--- SUMMARY ---")
    print(pdf_agent.summarize())

    question = safe_input("\nAsk a question about the document: ")
    if question:
        print("\n--- ANSWER ---")
        print(pdf_agent.ask(question))


def run_web_agent():
    web_agent = WebSearchAgent()

    query = input("\nEnter your query: ")
    result = web_agent.answer(query)

    print("\n--- ANSWER ---")
    print(result["answer"])

    print("\n--- SOURCES ---")
    for src in result["sources"]:
        print(src)
def safe_input(prompt):
    try:
        val = input(prompt).strip()
        if not val:
            raise ValueError("Input cannot be empty")
        return val
    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    print("System Ready: LLM + RAG + Web Agent")
    print("\n===== SLOOZE AI AGENT =====")
    print("1. LLM Demo")
    print("2. PDF RAG Agent")
    print("3. Web Search Agent")

    choice = input("Choose an option (1/2/3): ")
    logger.info(f"User selected option: {choice}")

    if choice == "1":
        run_llm_demo()
    elif choice == "2":
        run_pdf_agent()
    elif choice == "3":
        run_web_agent()
    else:
        print("Invalid choice")