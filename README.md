<div align="center">

# ⬡ FinAgent Global
### Multi-agent AI market research platform: 11 markets, evidence-backed Copilot, deterministic valuation

[![Live Demo](https://img.shields.io/badge/Live_Demo-finagent--ui.vercel.app-00ff9d?style=for-the-badge)](https://finagent-ui.vercel.app)
[![Frontend Repo](https://img.shields.io/badge/Frontend-finagent--ui-181717?style=for-the-badge&logo=github)](https://github.com/muralirevuri07-boop/finagent-ui)
[![API](https://img.shields.io/badge/API-Render-46E3B7?style=for-the-badge)](https://finagent-api-k9em.onrender.com/health)

</div>

---

## What it is

FinAgent Global takes a ticker from any of 11 markets and runs it through a **LangGraph multi-agent pipeline**: live news, market data, 10-year financials, sentiment, a deterministic DCF valuation and a scored signal. It also includes an **AI Research Copilot** that answers questions with citations, and a **Portfolio Intelligence engine** for risk analytics.

Design principle: **numbers are computed, not invented.** The LLM only writes qualitative text. Valuation, signal scoring, risk metrics and copilot calculations are all deterministic Python.

> ⚠️ **Not financial advice.** Educational and portfolio project. The UI shows a jurisdiction-specific notice (SEBI, SEC, FCA, BaFin, FSA, SFC, MAS) per market.

---

## Architecture

```
news_agent ──► rag_agent ──► financial_agent ──► historical_financials_agent
                                                         │
                                                         ▼
                              report_agent ◄── sentiment_agent
                                   │
                          valuation_engine (DCF) + signal_scorer
                                   │
                                   ▼
                               JSON response
```

Separate graphs:

```
Copilot:    validate_input ► retrieve_evidence ► run_calculations ► synthesise ► validate_citations
Portfolio:  market_data ► valuation ► risk_engine ► scenario   (no LLM)
```

---

## Features

| Area | What you get |
|---|---|
| **Analysis** | Live price, day/52W range, volume, 30-day price and volume charts, BUY/HOLD/SELL with confidence |
| **Valuation** | Deterministic 2-stage DCF with Bear / Base / Bull scenarios; P/E fallback when FCF data is missing |
| **Signal score** | 0–100 score from sentiment, valuation and momentum; unavailable components are excluded and rescaled, not faked |
| **Financials** | Up to 10 years of income statement, balance sheet and cash flow (FMP) with 2Y / 5Y / 10Y views |
| **Copilot** | Question answering with source IDs; every `[src-N]` citation is validated against retrieved evidence; fabricated IDs are stripped |
| **Portfolio** | Multi-currency valuation, volatility, Sharpe, VaR 95%, Expected Shortfall, max drawdown, correlation matrix, HHI concentration, scenario shocks |
| **Compare / Fear & Greed** | Multi-stock comparison, VIX + S&P500 + BTC fear/greed index |
| **Export** | PDF and TXT reports, with the correct regulatory disclaimer |

### Markets

US (NYSE/NASDAQ) · India NSE · India BSE · London LSE · Frankfurt XETRA · Tokyo · Hong Kong · Singapore · Crypto · Forex · Commodities

---

## Tech stack

**AI:** LangGraph · LangChain · Groq · LangSmith
**Data:** Financial Modeling Prep · Yahoo Finance · Alpha Vantage · Tavily · NewsAPI
**Backend:** FastAPI · Python 3.11 · Pydantic v2 · pandas · numpy · yfinance
**Frontend:** React · TypeScript · Recharts · jsPDF ([finagent-ui](https://github.com/muralirevuri07-boop/finagent-ui))
**Deploy:** Render (API) · Vercel (UI)
**Tests:** pytest (42 tests covering calculator, citation validator and copilot graph)

---

## API

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/analyse` | Full pipeline for one ticker |
| POST | `/research/ask` | Evidence-backed Copilot answer |
| POST | `/portfolio/analyse` | Portfolio valuation and risk |
| POST | `/compare` | Multi-stock comparison |
| GET | `/feargreed` | Fear and greed index |
| GET | `/news/general` | Global business news |
| GET | `/news/{ticker}` | Ticker-specific news |
| GET | `/health` | Health check |

```bash
curl -X POST https://finagent-api-k9em.onrender.com/analyse \
  -H "Content-Type: application/json" \
  -d '{"ticker":"NVDA","market":"US"}'
```

> Render free tier sleeps after inactivity. The first request can take 30–60 seconds.

---

## Run locally

```bash
git clone https://github.com/muralirevuri07-boop/finagent
cd finagent
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
cp .env.example .env           # then add your keys
python -m uvicorn api.main:app --reload
```

Run tests:

```bash
pytest tests/ -v
```

### Environment variables

```env
GROQ_API_KEY=
TAVILY_API_KEY=
FMP_API_KEY=
ALPHA_VANTAGE_API_KEY=
NEWSAPI_KEY=            # optional news fallback
LANGSMITH_API_KEY=      # optional tracing
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=FinAgent
```

**Never commit keys.** On Render, set them in the dashboard (`sync: false` in `render.yaml`).

---

## Known limitations (honest status)

- **Fundamentals coverage:** US and most European tickers get full fundamentals via FMP. For NSE/BSE and some Asian markets, free data tiers only give price, volume, 52-week range and (where available) market cap. P/E, margins and 10-year statements need a paid data plan.
- **DCF** shows "unavailable" when FCF or share data is missing, rather than guessing.
- **RAG / ChromaDB** is disabled on the free Render tier (512 MB RAM). The pipeline step is a stub and the Copilot fetches fresh evidence per question instead.
- **Signal Monitor** in the UI is illustrative demo data and is labelled as such. Real signals come only from the analysis pipeline.
- **No database:** portfolio holdings live in browser localStorage and are sent per request.
- Alpha Vantage free tier is 25 requests/day; responses are cached for 6 hours.

---

## Roadmap

- [ ] Paid data provider for NSE/BSE fundamentals and 10-year statements
- [ ] Data Trust Center: provider health, field-level provenance, quality scores
- [ ] Re-enable vector RAG with a lightweight store on a paid tier
- [ ] Walk-forward backtesting of the signal methodology
- [ ] Auth and persistent watchlists

---

## Author

**Murali Revuri** · AI Engineer, Hyderabad

[LinkedIn](https://www.linkedin.com/in/murali-revuri) · [GitHub](https://github.com/muralirevuri07-boop) · [Portfolio](https://murali-portfolio-self.vercel.app)

<div align="center">

⬡ LangGraph · Groq · FMP · Tavily · FastAPI · Not financial advice ⬡

</div>
