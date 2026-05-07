# Apify scraper — pulls social media stats for UC Cincinnati athletes
# Targets: Instagram, TikTok follower counts and engagement metrics
import pandas as pd
import os
from apify_client import ApifyClient
from dotenv import load_dotenv

load_dotenv()
APIFY_API_TOKEN = os.getenv("APIFY_API_TOKEN")
INSTAGRAM_POST_SCRAPER_ACTOR_ID = os.getenv("INSTAGRAM_POST_SCRAPER_ACTOR_ID")
client = ApifyClient(APIFY_API_TOKEN)


def build_usernames(athletes_df):
    ### Takes the dataframe, returns a list of instagram usernames
    handles = athletes_df["instagram_handle"]
    return handles.tolist()
    


def run_scraper(profile_urls): 
    run_input = {
        "username": profile_urls,
        "resultsType": "details",
        "resultsLimit":30
    }
    
    results = []
    try:
        run = client.actor(INSTAGRAM_POST_SCRAPER_ACTOR_ID).call(run_input=run_input)
    except Exception as e:
        print(f"[Apify] Actor run failed: {e}")
        return results
    try:
        for item in client.dataset(run["defaultDatasetId"]).iterate_items():
            insights = {
                "url": item.get("url"),
                "inputUrl": item.get("inputUrl"),
                "followersCount": item.get("followersCount"),
                "likesCount": item.get("likesCount"),
                "commentsCount": item.get("commentsCount"),
                "timestamp": item.get("timestamp"),
                "ownerUsername": item.get("ownerUsername"),
            }
            results.append(insights)
    except Exception as e:
        print(f"[Apify] Failed to fetch dataset: {e}")

    return results


def main():
    # reads athletes.csv
    # calls the three functions above in order
    # writes social_stats_raw.csv

    athletes_df = pd.read_csv("data/raw/athletes.csv")
    instagram_usernames = build_usernames(athletes_df)
    scraper_results = run_scraper(instagram_usernames)
    pd.DataFrame(scraper_results).to_csv("data/raw/social_stats_raw.csv", index=False)


if __name__ == "__main__":
    main()