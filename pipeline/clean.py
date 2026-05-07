import numpy as np
import pandas as pd


def open_files(nil_valuation, social_stats):
    try:
        nil_valuations_df = pd.read_csv(nil_valuation)
        socialStats_df = pd.read_csv(social_stats) 
    except FileNotFoundError: 
        print(f"Error: the file or files were not found")

    return nil_valuations_df, socialStats_df

def parse_value(value):
    value = str(value).strip()
    
    if value.lower() in ("none", "nan", ""):
        return None

    if "m" in value.lower():
        value = float(value.lower().replace('m', '')) * 1000000

    elif "k" in value.lower():
        value = float(value.lower().replace('k', '')) * 1000
        
    else:
        value = float(value)

    return value

def clean_data(valuations_df, socialStats_df):
    ## clean the nilValues and instagram follower counts

    valuations_df["nilValue"] = valuations_df["nilValue"].apply(parse_value)
    valuations_df["instagram_followers"] = valuations_df["instagram_followers"].apply(parse_value)

    socialStats_df = socialStats_df.dropna(subset=["likesCount"])
    socialStats_df = socialStats_df[socialStats_df["likesCount"] != -1]

    valuations_df.to_csv("data/processed/nil_valuations_clean.csv", index=False)             
    socialStats_df.to_csv("data/processed/social_stats_clean.csv", index=False)

def clean_college_stats(college_file):
    try:
        college_stats = pd.read_csv(college_file)
        college_stats["ppg"] = college_stats["Summary"].str.split(" ").str[0]                             
        college_stats["rpg"] = college_stats["Summary"].str.split(" ").str[2]
        college_stats["apg"] = college_stats["Summary"].str.split(" ").str[4]  

        return college_stats

    except Exception as e:
        print(f"Error: {e}")  

def merge_stats(athletes_path, stats_path):
    athletes_df = pd.read_csv(athletes_path)
    stats_df = pd.read_csv(stats_path)[["Player", "ppg", "rpg", "apg"]]
    stats_df = stats_df.rename(columns={"Player": "name"})
    merged = athletes_df.merge(stats_df, on="name", how="left")
    merged.to_csv("data/processed/athletes_clean.csv", index=False)
    

def main():
    nil_valuations = "data/raw/nil_valuations_raw.csv"
    social_stats = "data/raw/social_stats_raw.csv"

    nil_valuations_df, social_stats_df = open_files(nil_valuations, social_stats)

    clean_data(nil_valuations_df,social_stats_df)
    osu_clean = clean_college_stats("data/raw/osu_stats.csv")
    cincy_clean = clean_college_stats("data/raw/cincinnati.csv")

    college_stats = pd.concat([osu_clean, cincy_clean], ignore_index=True)
    college_stats.to_csv("data/processed/stats.csv")
    merge_stats("data/raw/athletes.csv", "data/processed/stats.csv")


    
if __name__ == "__main__":
    main()