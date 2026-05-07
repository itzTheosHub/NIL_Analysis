import pandas as pd
import numpy as np


def open_files(nil_valuation, social_stats):
    try:
        nil_valuations_df = pd.read_csv(nil_valuation)
        socialStats_df = pd.read_csv(social_stats) 
    except FileNotFoundError: 
        print(f"Error: the file or files were not found")

    return nil_valuations_df, socialStats_df


def engineer_social_stats(social_stats_df):

    aggregated_df = social_stats_df.groupby("inputUrl").agg(
          total_likes=("likesCount", "sum"),
          avg_likes=("likesCount", "mean"),                                                
          avg_comments=("commentsCount", "mean"),
          post_count=("likesCount", "count")
      ).reset_index()

    aggregated_df["instagram_handle"] = aggregated_df["inputUrl"].str.rstrip("/").str.split("/").str[-1]
    aggregated_df["social_score"] = aggregated_df["avg_likes"] + (aggregated_df["avg_comments"]*2)
    aggregated_df.to_csv("data/processed/social_stats_engineered.csv", index=False)
    return aggregated_df
    
def joinData(aggregated_df, athlete_file):
    # Joins the clean + engineered data with the athletes
    athletes_df = pd.read_csv(athlete_file)

    aggregated_df = aggregated_df.merge(athletes_df, on="instagram_handle", how="left")
    return aggregated_df

def join_stats(df, stats_file):
    stats_df = pd.read_csv(stats_file)
    stats_df = stats_df[["Player", "ppg", "rpg", "apg"]]
    
    athletes_engineered = df.merge(stats_df, left_on="name", right_on="Player", how="left")
    athletes_engineered = athletes_engineered.fillna({"ppg": 0, "rpg": 0, "apg": 0})
    result = athletes_engineered.drop(columns=["Player"])
    
    return result

def main():
    nil_valuations_df, social_stats_df = open_files("data/processed/nil_valuations_clean.csv", "data/processed/social_stats_clean.csv")
    aggregated_df = engineer_social_stats(social_stats_df)
    athletesFile = "data/raw/athletes.csv"
    joined_df = joinData(aggregated_df, athletesFile)
    final_df = join_stats(joined_df, "data/processed/stats.csv")
    final_df.to_csv("data/processed/athletes_engineered.csv", index=False)



if __name__ == "__main__":
    main()