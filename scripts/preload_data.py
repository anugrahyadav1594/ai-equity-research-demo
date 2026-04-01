"""
Pre-load demo data into ChromaDB for RAG.
Uses ONLY local hardcoded data. ZERO external API calls.
"""

import sys
import os

os.environ["ANONYMIZED_TELEMETRY"] = "False"
os.environ["CHROMA_TELEMETRY"] = "False"

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.ai.rag_engine import FinancialRAGEngine
from src.data.transcript_loader import SAMPLE_TRANSCRIPTS
from src.data.company_list import DEMO_COMPANIES
from src.data.sample_financials import get_sample_financial_text


def main():
    print("=" * 60)
    print("Pre-loading Demo Data into ChromaDB")
    print("Using LOCAL data only - NO external API calls")
    print("=" * 60)

    rag = FinancialRAGEngine()
    total_chunks = 0
    company_results = {}

    company_list = list(DEMO_COMPANIES.items())

    for idx, (symbol, info) in enumerate(company_list, 1):
        print(f"\n[{idx}/{len(company_list)}] {info['name']} ({symbol})")
        company_chunks = 0

        # 1. Company description
        try:
            chunks = rag.ingest_company_description(
                info["description"], info["name"]
            )
            company_chunks += chunks
            print(f"  [OK] Description: {chunks} chunks")
        except Exception as e:
            print(f"  [FAIL] Description: {e}")

        # 2. Financial data from hardcoded sample
        try:
            financial_text = get_sample_financial_text(symbol)
            if financial_text:
                chunks = rag.ingest_financial_summary(
                    financial_text, info["name"]
                )
                company_chunks += chunks
                print(f"  [OK] Financial data: {chunks} chunks")
            else:
                print(f"  [SKIP] No financial data for {symbol}")
        except Exception as e:
            print(f"  [FAIL] Financial data: {e}")

        # 3. Earnings transcripts
        if symbol in SAMPLE_TRANSCRIPTS:
            for quarter, transcript in SAMPLE_TRANSCRIPTS[symbol].items():
                try:
                    chunks = rag.ingest_earnings_transcript(
                        transcript, info["name"], quarter
                    )
                    company_chunks += chunks
                    print(f"  [OK] Transcript {quarter}: {chunks} chunks")
                except Exception as e:
                    print(f"  [FAIL] Transcript {quarter}: {e}")
        else:
            print(f"  [SKIP] No transcripts for {symbol}")

        company_results[symbol] = company_chunks
        total_chunks += company_chunks
        print(f"  >>> {symbol}: {company_chunks} chunks total")

    stats = rag.get_collection_stats()
    print(f"\n{'=' * 60}")
    print(f"PRE-LOADING COMPLETE!")
    print(f"{'=' * 60}")
    print(f"")
    print(f"Per-company breakdown:")
    for sym, count in company_results.items():
        status = "OK" if count > 0 else "EMPTY"
        print(f"  {sym:15s}: {count:3d} chunks  [{status}]")
    print(f"")
    print(f"Total chunks indexed: {total_chunks}")
    print(f"ChromaDB collection size: {stats['total_documents']}")
    print(f"\nLaunch the app with:")
    print(f"  python3 -m streamlit run Home.py")


if __name__ == "__main__":
    main()
