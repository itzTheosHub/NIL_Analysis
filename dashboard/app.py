import streamlit as st 
import pandas as pd
from charts import nil_by_player, average_comparison

def load(results_csv):

    results_df = pd.read_csv(results_csv)
    return results_df


def summary_metrics(results_df):
    # Splitting osu and uc results
    osu_df = results_df[results_df["school"] == "osu"]
    uc_df = results_df[results_df["school"] == "uc"]

    # Computing the averages and their gap
    osu_avg = osu_df["predicted_nil"].mean()
    uc_avg = uc_df["predicted_nil"].mean()
    gap = osu_avg - uc_avg

    col1, col2, col3 = st.columns(3)
    col1.metric("UC Avg Predicted NIL", f"${uc_avg:,.0f}")
    col2.metric("OSU Avg Predicted NIL", f"${osu_avg:,.0f}")
    col3.metric("NIL Gap (OSU - UC)", f"${gap:,.0f}")


def main():
    st.title("UC vs. Ohio State NIL Analysis")
    
    results_df = load("data/processed/results.csv")
    summary_metrics(results_df)

    school_filter = st.selectbox("Filter by School", ["Both", "UC", "OSU"])

    if school_filter == "UC":
        filtered_df = results_df[results_df["school"] == "uc"]
    elif school_filter == "OSU":
        filtered_df = results_df[results_df["school"] == "osu"]
    else:
        filtered_df = results_df
    
    # Sorting the players table
    st.dataframe(filtered_df[["name","school","position","ppg","rpg","apg","total_likes","avg_likes", "avg_comments", "social_score","predicted_nil"]].sort_values("predicted_nil", ascending=False))

    fig1 = nil_by_player(filtered_df)
    fig2 = average_comparison(results_df)
    st.plotly_chart(fig1)
    st.plotly_chart(fig2)

if __name__ == "__main__":
    main()

