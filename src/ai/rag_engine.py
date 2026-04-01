"""
RAG Engine using ChromaDB for the demo.
Uses LOCAL Mistral (via Ollama) for LLM + nomic-embed-text (via Ollama) for embeddings.
No API keys needed. Everything runs locally.
"""

import os
import hashlib
import logging
from typing import List, Dict, Optional

os.environ["ANONYMIZED_TELEMETRY"] = "False"
os.environ["CHROMA_TELEMETRY"] = "False"

import chromadb
from chromadb.config import Settings as ChromaSettings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma
from langchain.chains import RetrievalQA

logger = logging.getLogger(__name__)


class FinancialRAGEngine:
    """
    RAG engine for financial document analysis.
    Uses ChromaDB + local Mistral via Ollama + nomic-embed-text via Ollama.
    """

    def __init__(self, persist_directory: str = "./data/vectors"):
        self.persist_directory = persist_directory

        print("  Connecting to Ollama for embeddings (nomic-embed-text)...")
        self.embeddings = OllamaEmbeddings(
            model="nomic-embed-text",
            base_url="http://localhost:11434",
        )

        os.makedirs(persist_directory, exist_ok=True)

        self.chroma_client = chromadb.PersistentClient(
            path=persist_directory,
            settings=ChromaSettings(
                anonymized_telemetry=False,
            ),
        )

        self.vector_store = Chroma(
            client=self.chroma_client,
            collection_name="equity_research",
            embedding_function=self.embeddings,
        )

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            separators=["\n\n", "\n", ". ", "; ", ", ", " ", ""],
            length_function=len,
        )

        self.llm = ChatOllama(
            model="mistral",
            temperature=0.1,
            base_url="http://localhost:11434",
        )

    def ingest_text(self, text: str, metadata: dict) -> int:
        """Ingest a text document into the vector store"""
        if not text or not text.strip():
            return 0

        chunks = self.text_splitter.split_text(text)

        if not chunks:
            return 0

        metadatas = [metadata.copy() for _ in chunks]

        ids = [
            hashlib.md5(
                f"{metadata.get('company', '')}_{i}_{chunk[:50]}".encode()
            ).hexdigest()
            for i, chunk in enumerate(chunks)
        ]

        self.vector_store.add_texts(
            texts=chunks,
            metadatas=metadatas,
            ids=ids,
        )

        logger.info(
            f"Ingested {len(chunks)} chunks for {metadata.get('company', 'unknown')}"
        )
        return len(chunks)

    def ingest_earnings_transcript(
        self, transcript: str, company: str, quarter: str
    ) -> int:
        """Ingest an earnings call transcript"""
        metadata = {
            "source_type": "earnings_transcript",
            "company": company,
            "quarter": quarter,
            "document_type": "concall",
        }
        return self.ingest_text(transcript, metadata)

    def ingest_company_description(self, description: str, company: str) -> int:
        """Ingest company description text"""
        metadata = {
            "source_type": "company_description",
            "company": company,
            "document_type": "overview",
        }
        return self.ingest_text(description, metadata)

    def ingest_financial_summary(self, summary: str, company: str) -> int:
        """Ingest a financial data summary as searchable text"""
        metadata = {
            "source_type": "financial_data",
            "company": company,
            "document_type": "financials",
        }
        return self.ingest_text(summary, metadata)

    def query(self, question: str, company: str = None, k: int = 5) -> Dict:
        """Query the RAG system"""
        try:
            search_kwargs = {"k": k}
            if company:
                search_kwargs["filter"] = {"company": company}

            retriever = self.vector_store.as_retriever(
                search_kwargs=search_kwargs
            )

            qa_chain = RetrievalQA.from_chain_type(
                llm=self.llm,
                chain_type="stuff",
                retriever=retriever,
                return_source_documents=True,
            )

            result = qa_chain.invoke({"query": question})

            sources = []
            for doc in result.get("source_documents", []):
                sources.append({
                    "content": doc.page_content[:200] + "...",
                    "source_type": doc.metadata.get("source_type", "unknown"),
                    "company": doc.metadata.get("company", "unknown"),
                    "quarter": doc.metadata.get("quarter", ""),
                })

            return {
                "answer": result["result"],
                "sources": sources,
            }

        except Exception as e:
            logger.error(f"RAG query error: {e}")
            return {
                "answer": f"I encountered an error: {str(e)}. Make sure Ollama is running with: ollama serve",
                "sources": [],
            }

    def similarity_search(
        self, query: str, company: str = None, k: int = 5
    ) -> List[Dict]:
        """Perform similarity search without LLM generation"""
        try:
            filter_dict = {"company": company} if company else None
            results = self.vector_store.similarity_search_with_score(
                query=query,
                k=k,
                filter=filter_dict,
            )
            return [
                {
                    "content": doc.page_content,
                    "metadata": doc.metadata,
                    "score": float(score),
                }
                for doc, score in results
            ]
        except Exception as e:
            logger.error(f"Similarity search error: {e}")
            return []

    def get_collection_stats(self) -> Dict:
        """Get stats about what has been ingested"""
        try:
            collection = self.chroma_client.get_collection("equity_research")
            return {
                "total_documents": collection.count(),
                "name": collection.name,
            }
        except Exception:
            return {"total_documents": 0, "name": "equity_research"}

    def clear_collection(self):
        """Clear all documents from the collection"""
        try:
            self.chroma_client.delete_collection("equity_research")
            self.vector_store = Chroma(
                client=self.chroma_client,
                collection_name="equity_research",
                embedding_function=self.embeddings,
            )
            logger.info("Collection cleared successfully")
        except Exception as e:
            logger.error(f"Error clearing collection: {e}")
