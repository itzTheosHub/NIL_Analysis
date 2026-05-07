# UC & OSU NIL Analysis 
A data pipeline that benchmarks University of Cincinnati and Ohio State athletes valuations against public valuations to identify underpaid and overpaid athletes.

## How it works  
1. Scrape Instagram engagement and player statistics data via Apify tools
2. Clean and engineer features (social score, avg likes/comments)
3. Train a linear regression on national NIL benchmark data
4. Predict NIL values for UC and OSU athletes
5. Load results into PostgreSQL
6. Visualize in a Streamlit dashboard

## The Business Question
Most UC athletes have no public NIL valuation. This project uses a regression model trained on the top 20+ nationally ranked basketball players with public evaluations to predict what UC and OSU athletes should be valued at - and identify the gap.

## Tech Stack
- Python -- core language
- Apify -- Instagram scraping
- pandas -- data cleaning and feature engineering
- scikit-learn -- linear regression benchmark model
- PostgreSQL -- data storage
- Streamlit -- interactive dashboard
- Plotly -- charts
- Docker -- containerized deployment

## Findings
- UC averaged $1.74M predicted NIL vs. OSU's $1.67M about a $72,000 gap. This suggest UC's basketball roster, on a stats-per-player basis, could be underrepresented in the NIL market relative to their on-court performance. We can also see that the more prominent players per team did have a higher predicted_nil evaluation.
- On-court performance (points, rebounds, assists) is the primary driver of predicted NIL value
- Social engagement metrics (Instagram likes, comments) are displayed but were not found to be strong independent predictors with the available dataset


## How to Run
### With Docker (Recommended)
1. Make sure Docker is installed
2. Clone the repo
3. Add a `.env.docker` file with your DB credentials
4. run `docker compose up --build`
5. Open `http://localhost:8501`

### Local Setup
1. Clone the repo
2. Create a `.venv` and activate it
3. Run `pip install -r requirements.txt`
4. Add a `.env` file with your credentials
5. Run `streamlit run dashboard/app.py`

## Limitations
The model was only trained on the top 23 nationally ranked basketball players, which skews the predicted values high. A larger and more diverse training set would produce more realistic valuations. Since NIL is still fairly new, finding public NIL data on college athletes is difficult and often only rumored.

A future iteration could incorporate follower counts and engagement rates as model features to test whether social influence adds predictive power beyond player stats.

