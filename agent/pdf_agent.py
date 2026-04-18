# agent/pdf_agent.py
from pypdf import PdfReader
from agent.utils import clean_text, chunk_text
from agent.embeddings import EmbeddingModel
from agent.retriever import VectorStore
from agent.llm import LLMClient
from agent.logger import get_logger
logger = get_logger(__name__)

class PDFAgent:
    def __init__(self):
        self.embedder = EmbeddingModel()
        self.llm = LLMClient()
        self.vector_store = None

    def load_pdf(self, file_path):
        reader = PdfReader(file_path)
        text = ""

        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

        if not text.strip():
            return "Error: PDF has no readable text."

        text = clean_text(text)
        chunks = chunk_text(text)

        embeddings = self.embedder.encode(chunks)
        dim = len(embeddings[0])

        self.vector_store = VectorStore(dim)
        self.vector_store.add(embeddings, chunks)

        return f"Loaded PDF with {len(chunks)} chunks."

    def ask(self, question):
        if not self.vector_store:
            return "Please load a PDF first."
        query_embedding = self.embedder.encode(question)

        relevant_chunks = self.vector_store.search(query_embedding, k=4)

        context = "\n\n".join(relevant_chunks)
        logger.info("="*40)

        prompt = f"""
You are an AI assistant answering questions from a document.

Context:
{context}

Question:
{question}

Instructions:
- Answer only using the context
- Be concise and clear
"""

        return self.llm.generate(prompt)

    def summarize(self):
        summaries = []

        for chunk in self.vector_store.texts[:3]:
            prompt = f"Summarize this:\n{chunk}"
            summaries.append(self.llm.generate(prompt))

        final_prompt = f"""
Combine the following summaries into one clear summary:

{chr(10).join(summaries)}
"""

        return self.llm.generate(final_prompt)