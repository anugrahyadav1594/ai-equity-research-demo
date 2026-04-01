"""
Chart generators using Plotly for financial visualizations.
Clean, professional dark-theme charts.
"""

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from typing import Optional
from plotly.subplots import make_subplots


CHART_COLORS = {
    "bg": "#0e1117",
    "paper": "#0e1117",
    "grid": "#1e2a3a",
    "text": "#c8d6e5",
    "green": "#00c853",
    "red": "#ff1744",
    "blue": "#2563eb",
    "cyan": "#00e5ff",
    "orange": "#ff9100",
    "purple": "#aa00ff",
    "volume": "rgba(41, 121, 255, 0.15)",
}

# Base layout WITHOUT xaxis/yaxis to avoid conflicts with subplots
CHART_BASE_LAYOUT = dict(
    template="plotly_dark",
    plot_bgcolor=CHART_COLORS["bg"],
    paper_bgcolor=CHART_COLORS["paper"],
    font=dict(color=CHART_COLORS["text"], size=12),
    margin=dict(l=60, r=20, t=50, b=40),
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.02,
        xanchor="right",
        x=1,
        bgcolor="rgba(0,0,0,0)",
        font=dict(size=11),
    ),
)

# Full layout for non-subplot charts
CHART_LAYOUT = dict(
    **CHART_BASE_LAYOUT,
    xaxis=dict(
        gridcolor=CHART_COLORS["grid"],
        showgrid=True,
        gridwidth=0.5,
    ),
    yaxis=dict(
        gridcolor=CHART_COLORS["grid"],
        showgrid=True,
        gridwidth=0.5,
    ),
)


def create_candlestick_chart(history: pd.DataFrame, company_name: str) -> go.Figure:
    """Create a clean price chart with volume as subtle subplot."""

    fig = make_subplots(
        rows=2, cols=1,
        shared_xaxes=True,
        vertical_spacing=0.03,
        row_heights=[0.8, 0.2],
    )

    # Price line (cleaner than candlestick for generated data)
    fig.add_trace(
        go.Scatter(
            x=history.index,
            y=history['Close'],
            mode='lines',
            name='Price',
            line=dict(color=CHART_COLORS["blue"], width=2),
            fill='tozeroy',
            fillcolor='rgba(37, 99, 235, 0.08)',
        ),
        row=1, col=1,
    )

    # Moving averages
    if len(history) > 20:
        ma20 = history['Close'].rolling(window=20).mean()
        fig.add_trace(
            go.Scatter(
                x=history.index,
                y=ma20,
                mode='lines',
                name='20-Day MA',
                line=dict(color=CHART_COLORS["cyan"], width=1.5, dash='dot'),
            ),
            row=1, col=1,
        )

    if len(history) > 50:
        ma50 = history['Close'].rolling(window=50).mean()
        fig.add_trace(
            go.Scatter(
                x=history.index,
                y=ma50,
                mode='lines',
                name='50-Day MA',
                line=dict(color=CHART_COLORS["orange"], width=1.5, dash='dot'),
            ),
            row=1, col=1,
        )

    # Volume bars (in separate subplot)
    colors = [
        CHART_COLORS["green"] if c >= o else CHART_COLORS["red"]
        for o, c in zip(history['Open'], history['Close'])
    ]
    fig.add_trace(
        go.Bar(
            x=history.index,
            y=history['Volume'],
            name='Volume',
            marker_color=colors,
            marker_opacity=0.5,
            showlegend=False,
        ),
        row=2, col=1,
    )

    # Apply base layout properties individually (NOT spreading CHART_LAYOUT)
    fig.update_layout(
        template="plotly_dark",
        plot_bgcolor=CHART_COLORS["bg"],
        paper_bgcolor=CHART_COLORS["paper"],
        font=dict(color=CHART_COLORS["text"], size=12),
        margin=dict(l=60, r=20, t=50, b=40),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor="rgba(0,0,0,0)",
            font=dict(size=11),
        ),
        height=500,
        title=dict(
            text=f"{company_name}",
            font=dict(size=16, color="#e8edf5"),
            x=0,
        ),
        xaxis_rangeslider_visible=False,
        hovermode="x unified",
    )

    # Set axis properties separately for subplots
    fig.update_xaxes(gridcolor=CHART_COLORS["grid"], showgrid=True, gridwidth=0.5)
    fig.update_yaxes(gridcolor=CHART_COLORS["grid"], showgrid=True, gridwidth=0.5)
    fig.update_yaxes(title_text="Price (INR)", row=1, col=1)
    fig.update_yaxes(title_text="Vol", showgrid=False, row=2, col=1)

    return fig


def create_revenue_profit_chart(income_stmt: pd.DataFrame) -> Optional[go.Figure]:
    """Create revenue and profit trend bar chart."""
    if income_stmt is None or income_stmt.empty:
        return None

    try:
        fig = go.Figure()

        periods = [
            col.strftime('%b %Y') if hasattr(col, 'strftime') else str(col)
            for col in income_stmt.columns
        ]
        periods.reverse()

        if 'Total Revenue' in income_stmt.index:
            revenue = (income_stmt.loc['Total Revenue'] / 1e7).values[::-1]
            fig.add_trace(go.Bar(
                x=periods, y=revenue, name="Revenue",
                marker_color=CHART_COLORS["blue"],
                marker_opacity=0.85,
            ))

        if 'Net Income' in income_stmt.index:
            net_income = (income_stmt.loc['Net Income'] / 1e7).values[::-1]
            fig.add_trace(go.Bar(
                x=periods, y=net_income, name="Net Profit",
                marker_color=CHART_COLORS["green"],
                marker_opacity=0.85,
            ))

        fig.update_layout(
            **CHART_BASE_LAYOUT,
            title=dict(
                text="Revenue & Net Profit (INR Cr)",
                font=dict(size=14, color="#e8edf5"),
            ),
            barmode='group',
            height=380,
            bargap=0.3,
        )
        fig.update_xaxes(gridcolor=CHART_COLORS["grid"], showgrid=True, gridwidth=0.5)
        fig.update_yaxes(
            title_text="INR Crores",
            gridcolor=CHART_COLORS["grid"],
            showgrid=True,
            gridwidth=0.5,
        )

        return fig
    except Exception:
        return None


def create_margin_trend_chart(income_stmt: pd.DataFrame) -> Optional[go.Figure]:
    """Create margin trend line chart."""
    if income_stmt is None or income_stmt.empty:
        return None

    try:
        fig = go.Figure()

        periods = [
            col.strftime('%b %Y') if hasattr(col, 'strftime') else str(col)
            for col in income_stmt.columns
        ]
        periods.reverse()

        revenue_row = income_stmt.loc['Total Revenue'].values[::-1] \
            if 'Total Revenue' in income_stmt.index else None

        if revenue_row is not None:
            colors_names = [
                ('Gross Profit', 'Gross Margin', CHART_COLORS["cyan"]),
                ('Operating Income', 'Operating Margin', CHART_COLORS["orange"]),
                ('Net Income', 'Net Margin', CHART_COLORS["green"]),
            ]

            for row_name, label, color in colors_names:
                if row_name in income_stmt.index:
                    vals = income_stmt.loc[row_name].values[::-1]
                    margin = (vals / revenue_row * 100)
                    fig.add_trace(go.Scatter(
                        x=periods, y=margin, name=label,
                        mode='lines+markers',
                        line=dict(width=2.5, color=color),
                        marker=dict(size=8),
                    ))

        fig.update_layout(
            **CHART_BASE_LAYOUT,
            title=dict(
                text="Margin Trends (%)",
                font=dict(size=14, color="#e8edf5"),
            ),
            height=380,
            hovermode="x unified",
        )
        fig.update_xaxes(gridcolor=CHART_COLORS["grid"], showgrid=True, gridwidth=0.5)
        fig.update_yaxes(
            title_text="Margin (%)",
            gridcolor=CHART_COLORS["grid"],
            showgrid=True,
            gridwidth=0.5,
        )

        return fig
    except Exception:
        return None


def create_ratio_radar_chart(ratios: dict, company_name: str) -> go.Figure:
    """Create a filled radar chart for key ratios."""
    labels = []
    values = []

    ratio_mapping = {
        "Return on Equity (%)": ("ROE", 50),
        "Net Profit Margin (%)": ("Net Margin", 30),
        "Current Ratio": ("Liquidity", 3),
        "Debt to Equity": ("Low Debt", 2),
        "Asset Turnover": ("Efficiency", 2),
        "EBITDA Margin (%)": ("EBITDA Margin", 40),
        "Gross Margin (%)": ("Gross Margin", 60),
    }

    for ratio_name, (label, max_val) in ratio_mapping.items():
        val = ratios.get(ratio_name)
        if val is not None and val != "N/A":
            try:
                normalized = min(float(val) / max_val * 100, 100)
                if "Debt" in ratio_name:
                    normalized = max(100 - normalized, 0)
                labels.append(label)
                values.append(round(normalized, 1))
            except:
                pass

    if len(labels) < 3:
        return go.Figure()

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=values + [values[0]],
        theta=labels + [labels[0]],
        fill='toself',
        name=company_name,
        fillcolor='rgba(37, 99, 235, 0.2)',
        line=dict(color='#2563eb', width=2.5),
        marker=dict(size=6, color='#2563eb'),
    ))

    fig.update_layout(
        polar=dict(
            bgcolor="#0e1117",
            radialaxis=dict(
                visible=True,
                range=[0, 100],
                gridcolor="#1e2a3a",
                linecolor="#1e2a3a",
                tickfont=dict(color="#5a6a80", size=10),
            ),
            angularaxis=dict(
                gridcolor="#1e2a3a",
                linecolor="#1e2a3a",
                tickfont=dict(color="#c8d6e5", size=12),
            ),
        ),
        title=dict(
            text="Financial Health",
            font=dict(size=14, color="#e8edf5"),
        ),
        height=420,
        template="plotly_dark",
        plot_bgcolor="#0e1117",
        paper_bgcolor="#0e1117",
        font=dict(color="#c8d6e5"),
        margin=dict(l=60, r=60, t=50, b=40),
        showlegend=False,
    )

    return fig


def create_cashflow_chart(cashflow: pd.DataFrame) -> Optional[go.Figure]:
    """Create cash flow waterfall-style chart."""
    if cashflow is None or cashflow.empty:
        return None

    try:
        fig = go.Figure()

        periods = [
            col.strftime('%b %Y') if hasattr(col, 'strftime') else str(col)
            for col in cashflow.columns
        ]
        periods.reverse()

        items = [
            ('Operating Cash Flow', 'Operating CF', CHART_COLORS["blue"]),
            ('Capital Expenditure', 'Capex', CHART_COLORS["red"]),
            ('Free Cash Flow', 'Free CF', CHART_COLORS["green"]),
        ]

        for row_name, label, color in items:
            if row_name in cashflow.index:
                vals = (cashflow.loc[row_name] / 1e7).values[::-1]
                fig.add_trace(go.Bar(
                    x=periods, y=vals, name=label,
                    marker_color=color, marker_opacity=0.85,
                ))

        fig.update_layout(
            **CHART_BASE_LAYOUT,
            title=dict(
                text="Cash Flow Trends (INR Cr)",
                font=dict(size=14, color="#e8edf5"),
            ),
            barmode='group',
            height=380,
        )
        fig.update_xaxes(gridcolor=CHART_COLORS["grid"], showgrid=True, gridwidth=0.5)
        fig.update_yaxes(
            title_text="INR Crores",
            gridcolor=CHART_COLORS["grid"],
            showgrid=True,
            gridwidth=0.5,
        )

        return fig
    except:
        return None
