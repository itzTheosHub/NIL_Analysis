# NIL Valuation Analysis — Project Tracker

**Goal:** Scrape social media and NIL valuation data for UC Cincinnati AND a Power 4 comparison school (Ohio State). Use the Power 4 dataset to build a social-to-NIL benchmark, then apply it to UC athletes to answer: *what should UC be paying its athletes?*  
**Deadline:** ~2026-05-06 (a few days)  
**Resume angle:** Cross-program NIL benchmarking — scrape, engineer, model, visualize, containerize.

---

## Core Analysis Question

> "Given a UC Cincinnati athlete's social footprint, what would the NIL market pay them if they played at a school with a mature NIL ecosystem?"

The Power 4 school (Ohio State) provides a dense, well-valued dataset to establish the relationship between social metrics and NIL value. That relationship becomes the benchmark. UC athletes — many of whom have no On3 valuation at all — get a *predicted* NIL value derived from the benchmark, surfacing where the program is underpaying relative to market rate.

---

## Status Legend
- `[ ]` Not started
- `[~]` In progress
- `[x]` Done

---

## Stack
| Layer | Tool |
|-------|------|
| Scraping | Apify (Instagram, TikTok) + requests/BeautifulSoup (On3) |
| Data engineering | Python + pandas + scikit-learn (benchmark model) |
| Storage | PostgreSQL (via Docker) |
| Dashboard | Streamlit + Plotly |
| Containerization | Docker + docker-compose |

---

## Suggested Project Structure
```
nil_analysis/
├── scraping/
│   ├── apify_scraper.py       # Social media stats via Apify
│   └── on3_scraper.py         # NIL valuations from on3.com (both schools)
├── data/
│   ├── raw/                   # Raw CSV output from scrapers (gitignore this)
│   └── processed/             # Cleaned, normalized data
├── pipeline/
│   ├── clean.py               # Normalize and validate raw data
│   ├── engineer.py            # Feature engineering (engagement rate, social_score, predicted NIL)
│   ├── benchmark.py           # Fit benchmark model on Power 4 data, predict for UC
│   └── load.py                # Load processed data into PostgreSQL
├── dashboard/
│   ├── app.py                 # Streamlit entry point
│   └── charts.py              # Chart components
├── db/
│   └── schema.sql             # PostgreSQL table definitions
├── docker-compose.yml         # Spins up Postgres + Streamlit together
├── Dockerfile                 # Streamlit app container
├── requirements.txt
├── .env                       # DB credentials — do NOT commit
├── .env.example               # Safe template to commit
├── .gitignore
└── PROJECT.md
```

---

## Phases

### Phase 1 — Data Collection
- [x] Create Apify account and set up Instagram Post Scraper actor
- [x] Compile UC Cincinnati + Ohio State basketball roster (~30 players) → `data/raw/athletes.csv`
- [x] Run Apify scraper for both schools — post-level Instagram data → `data/raw/social_stats_raw.csv`
- [x] NIL valuations: On3 scraping blocked (JS-rendered, navigation timeout) — 23 national top basketball valuations entered manually → `data/raw/nil_valuations_raw.csv`
- Note: Follower counts not available from post scraper. `instagram_followers` manually added to nil_valuations_raw.csv for benchmark training set. UC/OSU athletes use `social_score` as proxy.

### Phase 2 — Data Engineering
- [x] `pipeline/clean.py` — parses "4.2M"/"542k" → floats, drops null/-1 likesCount rows, writes to `data/processed/`
- [x] `pipeline/engineer.py` — groupby aggregation per athlete, extracts instagram_handle, computes `social_score = avg_likes + (avg_comments * 2)`, joins with athletes.csv → `data/processed/athletes_engineered.csv`
- [ ] `pipeline/load.py` — load final data into PostgreSQL
- [ ] `db/schema.sql` — define tables

### Phase 3 — Benchmark Model (`benchmark.py`)
- [ ] Train linear regression on national NIL data: `instagram_followers` + `social_score` → `nilValue`
- [ ] Apply model to UC/OSU athletes to generate `predicted_nil`
- [ ] Compute `nil_gap` = `predicted_nil` - `actual_nil` (null for athletes with no valuation)
- [ ] Flag athletes: Underpaid / Fairly Paid / Overpaid based on gap threshold
- [ ] Store `predicted_nil`, `nil_gap`, `valuation_flag` back to DB

### Phase 4 — Dashboard (Streamlit)
- [ ] School toggle: view UC, Ohio State, or side-by-side
- [ ] Athlete table: sortable by social score, actual NIL, predicted NIL, gap
- [ ] Bar chart: actual vs predicted NIL value per athlete
- [ ] "Underpaid athletes" spotlight — UC players with large positive nil_gap
- [ ] Scatter: engagement rate vs NIL value, colored by school
- [ ] Filters: sport (basketball / football), sort by metric

### Phase 5 — Containerization
- [ ] Write `Dockerfile` for Streamlit app
- [ ] Write `docker-compose.yml` — two services: `postgres` + `app`
- [ ] Add `.env.example` with placeholder DB credentials
- [ ] Test full stack with `docker-compose up` from a clean state
- [ ] Confirm dashboard loads and queries live Postgres data

### Phase 6 — Wrap Up
- [ ] Write README (project overview, setup instructions, screenshots)
- [ ] Add `.gitignore` (exclude `data/raw/`, `.env`, `__pycache__`)
- [ ] Take screenshots of dashboard for resume/portfolio
- [ ] Push to GitHub
- [ ] Add to resume with bullet points

---

## Key Notes & Decisions

**Why Ohio State as the comparison school?**  
Same state as UC — relevant regional context. Ohio State has one of the most active NIL ecosystems in the country, giving dense On3 valuation data to train the benchmark on. The contrast ("Power 4 vs AAC") sharpens the story.

**Why Apify over DIY scraping?**  
Instagram and TikTok block scrapers aggressively. Apify is a professional tool that handles this — it has a free tier, is used by real companies, and is worth knowing.

**Why PostgreSQL over SQLite?**  
Better resume signal. Also fits the Docker story — `docker-compose up` spins up both the database and the app together, fully self-contained.

**Why not Supabase?**  
Supabase adds an external cloud dependency which breaks the containerization story. The whole point of Docker here is that anyone can clone the repo and run everything locally in one command.

**Why not Airflow or dbt?**  
Both are worth learning but would each add a full day. Scope is tight — better to execute this cleanly than add tools that go half-implemented.

**On3 as the valuation source:**  
On3 NIL valuations are publicly listed per athlete. For athletes without a valuation (common for UC), the benchmark model fills the gap with a predicted value based on social metrics calibrated against Ohio State's data.

**Benchmark model scope:**  
Keep it simple — linear regression or a shallow gradient boost on 3-4 features. The point is the *output* (predicted NIL, gap, flags), not model sophistication. This is a data engineering portfolio piece, not an ML paper.

**Data volume:**  
UC (~100 athletes) + Ohio State (~100 athletes) = ~200 records. Still a small dataset — fine. Ohio State will have higher On3 coverage (~60-70%), UC lower (~20-30%). That asymmetry is the whole story.

---

## Log

### 2026-05-03
- Project scoped and stack decided
- Decided on standalone repo (not connected to nil-card codebase)
- Structure and phases defined
- Pivoted to cross-program comparison: added Ohio State as Power 4 benchmark school
- New core question: "what should UC be paying its athletes?" via benchmark model
- Added `benchmark.py` pipeline step and `predicted_nil` / `nil_gap` features

### 2026-05-04
- Apify Instagram Post Scraper fully working — `scraping/apify_scraper.py` complete
- On3 scraping abandoned after both Apify Web Scraper and Playwright timed out — site blocks automation
- 23 national basketball NIL valuations entered manually into `data/raw/nil_valuations_raw.csv`
- `pipeline/clean.py` complete — handles M/k value parsing, drops bad likesCount rows
- `pipeline/engineer.py` complete — aggregation, social_score, athletes join, writes `data/processed/athletes_engineered.csv`
- Up next: `pipeline/benchmark.py`
