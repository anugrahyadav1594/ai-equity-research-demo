"""
AI Financial Analyst - The main orchestrator.
Uses LOCAL Mistral via Ollama. No API keys needed.
Falls back to sample data when Yahoo is blocked.
"""

import os
import json
import logging
from typing import Dict, Optional

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

from src.data.stock_data import IndianStockData
from src.data.news_fetcher import NewsFetcher
from src.data.transcript_loader import TranscriptLoader
from src.data.company_list import get_company
from src.analysis.ratio_engine import RatioEngine
from src.ai.prompts import (
    SYSTEM_PROMPT,
    COMPANY_ANALYSIS_PROMPT,
    EARNINGS_ANALYSIS_PROMPT,
    RATIO_ANALYSIS_PROMPT,
    CHAT_PROMPT,
)

logger = logging.getLogger(__name__)


class AIFinancialAnalyst:
    """Orchestrates all AI analysis using local Mistral."""

    def __init__(self):
        self.llm = ChatOllama(
            model="mistral",
            temperature=0.15,
            base_url="http://localhost:11434",
        )
        self.news_fetcher = NewsFetcher()
        self.transcript_loader = TranscriptLoader()

    def _get_financial_summary(self, stock: IndianStockData) -> str:
        """Build a text summary of financial data for the AI."""
        try:
            info = stock.get_company_info()
            ratios = stock.get_key_ratios()

            summary_parts = [
                f"Company: {info.get('Name', 'N/A')}",
                f"Sector: {info.get('Sector', 'N/A')}",
                f"Industry: {info.get('Industry', 'N/A')}",
                f"Market Cap: {info.get('Market Cap', 'N/A')}",
                "",
                "KEY RATIOS:",
            ]

            for key, value in ratios.items():
                summary_parts.append(f"  {key}: {value}")

            is_ = stock.get_income_statement()
            if is_ is not None and not is_.empty:
                summary_parts.append("\nINCOME STATEMENT (Latest Year, Crores):")
                for row in is_.index[:10]:
                    try:
                        val = is_.loc[row].iloc[0]
                        if val and not str(val) == 'nan':
                            summary_parts.append(
                                f"  {row}: Rs {float(val)/1e7:,.2f} Cr"
                            )
                    except:
                        pass

            bs = stock.get_balance_sheet()
            if bs is not None and not bs.empty:
                summary_parts.append("\nBALANCE SHEET (Latest, Crores):")
                for row in bs.index[:10]:
                    try:
                        val = bs.loc[row].iloc[0]
                        if val and not str(val) == 'nan':
                            summary_parts.append(
                                f"  {row}: Rs {float(val)/1e7:,.2f} Cr"
                            )
                    except:
                        pass

            return "\n".join(summary_parts)
        except Exception as e:
            logger.error(f"Error building financial summary: {e}")
            return "Financial data unavailable."

    def generate_research_note(self, symbol: str) -> str:
        """Generate a comprehensive AI research note."""
        try:
            company_info = get_company(symbol)
            stock = IndianStockData(symbol)

            financial_data = self._get_financial_summary(stock)
            ratios = stock.get_key_ratios()

            news = self.news_fetcher.get_news_as_text(
                company_info.get("name", symbol)
            )

            transcript = self.transcript_loader.get_transcript(symbol)
            earnings_insights = "No earnings call transcript available for this demo."
            if transcript:
                earnings_insights = transcript[:3000]

            prompt = ChatPromptTemplate.from_messages([
                ("system", SYSTEM_PROMPT),
                ("human", COMPANY_ANALYSIS_PROMPT),
            ])

            chain = prompt | self.llm

            response = chain.invoke({
                "company_name": company_info.get("name", symbol),
                "symbol": symbol,
                "financial_data": financial_data,
                "ratios": json.dumps(ratios, indent=2, default=str),
                "news": news,
                "earnings_insights": earnings_insights,
            })

            return response.content

        except Exception as e:
            logger.error(f"Error generating research note: {e}")
            return f"Error generating analysis: {str(e)}. Make sure Ollama is running: ollama serve"

    def analyze_earnings_call(self, symbol: str, quarter: str = "Q3 FY26") -> str:
        """Analyze an earnings call transcript."""
        try:
            company_info = get_company(symbol)
            stock = IndianStockData(symbol)

            transcript = self.transcript_loader.get_transcript(symbol, quarter)
            if not transcript:
                return f"No earnings call transcript available for {symbol} {quarter}."

            financial_data = self._get_financial_summary(stock)

            prompt = ChatPromptTemplate.from_messages([
                ("system", SYSTEM_PROMPT),
                ("human", EARNINGS_ANALYSIS_PROMPT),
            ])

            chain = prompt | self.llm

            response = chain.invoke({
                "company_name": company_info.get("name", symbol),
                "symbol": symbol,
                "quarter": quarter,
                "transcript": transcript,
                "financial_data": financial_data,
            })

            return response.content

        except Exception as e:
            logger.error(f"Error analyzing earnings call: {e}")
            return f"Error: {str(e)}"

    def analyze_ratios(self, symbol: str) -> str:
        """AI-powered ratio analysis."""
        try:
            company_info = get_company(symbol)
            stock = IndianStockData(symbol)

            is_ = stock.get_income_statement()
            bs = stock.get_balance_sheet()
            cf = stock.get_cashflow()

            engine = RatioEngine(is_, bs, cf, stock.info)
            all_ratios = engine.get_all_ratios()

            prompt = ChatPromptTemplate.from_messages([
                ("system", SYSTEM_PROMPT),
                ("human", RATIO_ANALYSIS_PROMPT),
            ])

            chain = prompt | self.llm

            response = chain.invoke({
                "company_name": company_info.get("name", symbol),
                "ratios": json.dumps(all_ratios, indent=2, default=str),
                "sector": company_info.get("sector", "Unknown"),
            })

            return response.content

        except Exception as e:
            logger.error(f"Error analyzing ratios: {e}")
            return f"Error: {str(e)}"

    def chat(self, question: str, symbol: str, context: str = "") -> str:
        """Answer a specific question about a company."""
        try:
            company_info = get_company(symbol)
            stock = IndianStockData(symbol)

            if not context:
                context = self._get_financial_summary(stock)

                transcript = self.transcript_loader.get_transcript(symbol)
                if transcript:
                    context += f"\n\nEARNINGS CALL HIGHLIGHTS:\n{transcript[:2000]}"

                news = self.news_fetcher.get_news_as_text(
                    company_info.get("name", symbol), num_articles=3
                )
                context += f"\n\n{news}"

            prompt = ChatPromptTemplate.from_messages([
                ("system", SYSTEM_PROMPT),
                ("human", CHAT_PROMPT),
            ])

            chain = prompt | self.llm

            response = chain.invoke({
                "company_name": company_info.get("name", symbol),
                "context": context,
                "question": question,
            })

            return response.content

        except Exception as e:
            logger.error(f"Chat error: {e}")
            return f"Error: {str(e)}"
