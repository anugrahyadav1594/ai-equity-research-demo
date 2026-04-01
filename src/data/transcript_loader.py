"""
Earnings Call Transcript Loader.
For the demo, we use pre-created sample transcripts.
In production, this would scrape from Trendlyne/BSE/NSE.
"""

import os
from typing import Optional
import logging

logger = logging.getLogger(__name__)

SAMPLE_TRANSCRIPTS = {
    "RELIANCE": {
        "Q3 FY26": """
RELIANCE INDUSTRIES LIMITED - Q3 FY26 EARNINGS CONFERENCE CALL TRANSCRIPT

Date: January 17, 2026
Participants: Mukesh Ambani (Chairman), Srikanth Venkatachari (CFO), Analysts from Goldman Sachs, Morgan Stanley, JP Morgan, CLSA

MANAGEMENT COMMENTARY:

Mukesh Ambani: Good evening, everyone. I am pleased to report another strong quarter for Reliance Industries. Our consolidated revenue for Q3 FY26 stood at Rs 2,45,000 crores, representing a 12% year-on-year growth. EBITDA came in at Rs 48,500 crores, up 15% YoY with margins expanding 50 basis points to 19.8%.

Our O2C (Oil-to-Chemicals) segment delivered EBITDA of Rs 16,800 crores, up 8% YoY, driven by improved refining margins and higher downstream chemical volumes. Singapore GRM averaged $7.2 per barrel this quarter compared to $6.5 last year.

Jio Platforms continued its stellar growth trajectory. Revenue grew 18% YoY to Rs 38,200 crores. ARPU improved to Rs 203.5, up from Rs 181.7 a year ago. We added 11.2 million net subscribers during the quarter, taking our total subscriber base to 489 million. The tariff hikes implemented in Q2 have been fully absorbed with minimal churn.

Retail business delivered revenue of Rs 82,500 crores, up 22% YoY. The new commerce (JioMart) integration is progressing well with 24,500 stores now operational. EBITDA margins in retail improved to 8.2% from 7.1% a year ago.

New Energy: Our solar cell manufacturing at the Dhirubhai Ambani Green Energy Giga Complex in Jamnagar has commenced trial production. We expect commercial production to begin in Q1 FY27. Total capex deployed in new energy this quarter was Rs 4,200 crores.

Debt: Net debt stood at Rs 78,400 crores as of December 31, 2025, compared to Rs 92,100 crores a year ago. Net debt to EBITDA improved to 0.41x from 0.52x.

CFO Srikanth Venkatachari: Cash from operations was Rs 42,800 crores for the quarter. Free cash flow after capex was Rs 18,200 crores. Total capex for the quarter was Rs 24,600 crores, of which Rs 12,400 crores was in digital services, Rs 4,200 crores in new energy, Rs 5,800 crores in O2C, and Rs 2,200 crores in retail.

ANALYST Q&A:

Goldman Sachs: Could you provide guidance on Jio ARPU trajectory? Are further tariff hikes planned?
Management: We believe ARPU has significant headroom to grow toward Rs 250-260 over the next 12-18 months. Timing of tariff hikes will depend on competitive dynamics, but we are confident in the upward trajectory.

Morgan Stanley: What is the expected capex for FY27, and how will it be split across segments?
Management: We expect total capex of Rs 95,000-100,000 crores in FY27. Roughly 40% digital services, 20% new energy, 25% O2C, and 15% retail. The new energy share will increase significantly as the Jamnagar complex ramps up.

JP Morgan: Can you elaborate on the margin improvement in retail? Is this sustainable?
Management: The retail margin improvement is structural. It is driven by three factors: (1) higher private label penetration now at 35% vs 28% a year ago, (2) better supply chain efficiency from JioMart integration, and (3) operating leverage from same-store sales growth of 14%. We believe 10%+ EBITDA margins are achievable by FY28.

CLSA: What is the outlook for refining margins given the global demand-supply dynamics?
Management: We expect GRM to remain in the $6-8 range. Our complexity advantage continues to provide $3-4 premium over Singapore benchmark. We are also increasing the proportion of high-value chemical products in our output mix.

CONCLUSION:
Mukesh Ambani: In summary, all our businesses are performing well. We remain committed to our growth plans across digital services, retail, and new energy while maintaining a strong balance sheet. We expect FY26 to be another year of strong double-digit earnings growth. Thank you.
""",
    },
    "TCS": {
        "Q3 FY26": """
TATA CONSULTANCY SERVICES - Q3 FY26 EARNINGS CONFERENCE CALL TRANSCRIPT

Date: January 13, 2026
Participants: K Krithivasan (CEO & MD), Samir Seksaria (CFO), Milind Lakkad (CHRO)

MANAGEMENT COMMENTARY:

K Krithivasan: Thank you and good evening. We are pleased to report a solid Q3 FY26. Revenue for the quarter was Rs 65,200 crores in rupee terms, a growth of 6.8% YoY. In constant currency terms, revenue grew 4.2% YoY and 1.8% QoQ.

Operating margin (EBIT) came in at 26.2%, an improvement of 40 basis points QoQ. Net profit was Rs 12,800 crores, up 8.1% YoY.

Deal wins for the quarter were strong at $10.2 billion in TCV (Total Contract Value), our second-best quarter ever. We signed 5 large deals each above $100 million. The deal pipeline remains robust across all verticals.

Segment Performance:
- BFSI (Banking, Financial Services and Insurance): Revenue grew 5.8% YoY. We see good demand for cloud migration and GenAI-led transformation in banking.
- Retail and Consumer: Revenue grew 3.2% YoY. Recovery continues but remains cautious with discretionary spend still being evaluated by clients.
- Communications and Media: Revenue grew 8.5% YoY. Strong 5G network transformation deals are driving this growth.
- Life Sciences and Healthcare: Revenue grew 9.2% YoY, the fastest growing vertical this quarter.
- Manufacturing: Revenue grew 4.5% YoY.

Geography-wise:
- North America: 52% of revenue, grew 3.8% YoY
- UK: 15% of revenue, grew 6.2% YoY
- Continental Europe: 16% of revenue, grew 5.1% YoY
- India: 7% of revenue, grew 12.5% YoY (driven by BSNL 4G/5G deal)
- Rest of World: 10% of revenue, grew 7.8% YoY

CFO Samir Seksaria: Cash conversion was excellent at 107% of net income. We returned Rs 18,400 crores to shareholders in the first 9 months through dividends and buybacks. Net cash position stands at Rs 52,600 crores.

CHRO Milind Lakkad: We added net 5,452 employees this quarter. Total headcount stands at 6,15,800. LTM attrition improved to 12.1% from 14.2% a year ago. We have trained over 400,000 employees on GenAI skills.

ANALYST Q&A:

Analyst (Nomura): On GenAI what is the revenue contribution from GenAI-specific deals?
Management: GenAI is increasingly embedded in all our deals rather than standalone. We estimate about 3-4% of new deal TCV has a significant GenAI component, up from 1% a year ago. More importantly, GenAI is helping us win deals by demonstrating productivity improvement of 20-40% on specific use cases.

Analyst (UBS): What is the margin outlook for FY27?
Management: We aspire to maintain the 26-28% EBIT margin band. Tailwinds from operating leverage and pyramid correction will offset investments in GenAI capability building and potential wage inflation.

Analyst (Jefferies): Are you seeing any impact from the US economic slowdown?
Management: Our client conversations remain positive. Decision-making cycles have shortened compared to last year. The pipeline is at an all-time high. We expect BFSI to continue recovering, and manufacturing and healthcare to remain strong.
""",
    },
    "HDFCBANK": {
        "Q3 FY26": """
HDFC BANK LIMITED - Q3 FY26 EARNINGS CONFERENCE CALL TRANSCRIPT

Date: January 22, 2026
Participants: Sashidhar Jagdishan (CEO), Srinivasan Vaidyanathan (CFO)

MANAGEMENT COMMENTARY:

Sashidhar Jagdishan: Good evening. Q3 FY26 has been another quarter of consistent execution for HDFC Bank. Let me take you through the key highlights.

Net Interest Income (NII) grew 10.2% YoY to Rs 31,200 crores. Net Interest Margin (NIM) stood at 3.55%, improved from 3.42% in the previous quarter.

Advances grew 14.5% YoY to Rs 26.8 lakh crores. The growth was well-diversified:
- Retail loans grew 17.2% YoY (56% of total advances)
- Commercial and Rural Banking grew 15.8% YoY (23% of total)
- Corporate loans grew 8.5% YoY (21% of total)

Deposits grew 16.2% YoY to Rs 28.5 lakh crores. CASA ratio stood at 38.2%, improving from 36.8% in Q2 FY26. The merger-related deposit integration is now largely complete.

Asset Quality: Gross NPA ratio improved to 1.24% from 1.36% last quarter. Net NPA stood at 0.32%. Provision Coverage Ratio was 74%. Slippages were Rs 3,800 crores, down from Rs 4,200 crores in Q2.

Net profit for the quarter was Rs 17,800 crores, up 21.2% YoY. ROA was 2.05% and ROE was 17.8%.

CFO Srinivasan Vaidyanathan: Our Capital Adequacy Ratio (CAR) stands at 18.5%, well above the regulatory requirement. CET1 ratio is 16.8%. The bank is well-capitalized for growth.

Operating expenses grew 12.5% YoY. Cost-to-Income ratio improved to 38.8% from 40.1% a year ago. Technology spends accounted for Rs 4,200 crores this quarter. We are investing heavily in AI/ML-based credit underwriting and digital infrastructure.

Branch count now stands at 9,200 across India. We added 120 branches in Q3.

ANALYST Q&A:

Analyst (Macquarie): NIM improvement was impressive. What is driving it and is it sustainable?
Management: Three factors: (1) repricing of the erstwhile HDFC Ltd loan book at higher rates, (2) improved CASA mix, and (3) optimization of the wholesale funding book. We expect NIMs to stabilize in the 3.50-3.65% range over the coming quarters.

Analyst (CLSA): What is the outlook on credit costs?
Management: We are guiding for credit costs of 40-50 basis points for FY26. Q3 credit cost was 42 bps. The retail book quality remains strong, and we do not see stress in the corporate book. Unsecured retail (personal loans, credit cards) bears watching, but our portfolio quality metrics remain within comfort levels.

Analyst (Bernstein): Can you comment on the competitive landscape in retail lending?
Management: Competition remains intense, particularly in home loans and personal loans. However, our superior underwriting, distribution reach, and cross-sell capability give us a sustainable edge. We are not chasing market share at the expense of quality.
""",
    },
}


class TranscriptLoader:
    """Loads earnings call transcripts for demo companies"""

    def __init__(self, transcript_dir: str = "data/transcripts"):
        self.transcript_dir = transcript_dir

    def get_transcript(self, symbol: str, quarter: str = "Q3 FY26") -> Optional[str]:
        """Get earnings call transcript for a company"""
        file_path = os.path.join(
            self.transcript_dir, f"{symbol}_{quarter.replace(' ', '_')}.txt"
        )
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()

        company_data = SAMPLE_TRANSCRIPTS.get(symbol, {})
        return company_data.get(quarter)

    def get_available_transcripts(self, symbol: str) -> list:
        """Get list of available quarters for a company"""
        available = []

        if symbol in SAMPLE_TRANSCRIPTS:
            available.extend(SAMPLE_TRANSCRIPTS[symbol].keys())

        if os.path.exists(self.transcript_dir):
            for f in os.listdir(self.transcript_dir):
                if f.startswith(symbol) and f.endswith('.txt'):
                    quarter = f.replace(f"{symbol}_", "").replace(".txt", "").replace("_", " ")
                    if quarter not in available:
                        available.append(quarter)

        return available if available else ["No transcripts available"]

    def get_all_transcripts_text(self, symbol: str) -> str:
        """Get all available transcripts as a single text block"""
        all_text = []
        for quarter in self.get_available_transcripts(symbol):
            transcript = self.get_transcript(symbol, quarter)
            if transcript:
                all_text.append(transcript)
        return "\n\n---\n\n".join(all_text) if all_text else ""
