# On3 scraper — pulls publicly listed NIL valuations for UC Cincinnati athletes
# Source: on3.com/nil/rankings/
import pandas as pd
import os
from apify_client import ApifyClient
from dotenv import load_dotenv

load_dotenv()
APIFY_API_TOKEN = os.getenv("APIFY_API_TOKEN")
client = ApifyClient(APIFY_API_TOKEN)



def run_scraper():
    results = []



    run_input = {
        "startUrls": [
            {"url": "https://www.on3.com/nil/rankings/player/college/basketball/"}
        ],
        "pageFunction": """
            async ({ page, request, log, pushData }) => {
                                                                                                                                             
                await page.waitForSelector('.NilPlayerRankingItem_itemContainer__JO4vA');

      
                const athletes = await page.$$eval('.NilPlayerRankingItem_itemContainer__JO4vA',
                (containers) => {
                        return containers.map(container => {                                                          
                            const rankEl = container.querySelector('.NilPlayerRankingItem_playerRank__qvvJP');
                            const nameEl = container.querySelector('.NilPlayerRankingItem_name__FU_w4 a');
                            const schoolEl = container.querySelector('.NilPlayerRankingItem_highSchool__9YfhQ');
                            const nilValueEl = container.querySelector('.NilPlayerRankingItem_valuationCurrency__07B4a');

                            return {
                                rank: rankEl ? rankEl.innerText.trim() : null,
                                name: nameEl ? nameEl.innerText.trim() : null,
                                school: schoolEl ? schoolEl.innerText.trim() : null,
                                nilValue: nilValueEl ? nilValueEl.innerText.trim() : null,
                                profileUrl: nameEl ? nameEl.href : null
                            };
                        })
                    });

      
        await pushData(athletes);
    }
        """
    }

    try:
        run = client.actor('apify/playwright-scraper').call(run_input=run_input)
    except Exception as e:
        print(f"[Apify] Actor run failed: {e}")
        run = None

    if run:
        try:
            for item in client.dataset(run["defaultDatasetId"]).iterate_items():
                try:
                    insights = {
                        "name": item.get("name"),
                        "school": item.get("school"),
                        "nilValue": item.get("nilValue"),
                        "on3_url": item.get("profileUrl"),
                        "rank": item.get("rank"),
                        "sport": "basketball"
                    }
                    results.append(insights)
                except Exception as e:
                    print(f"[Apify] insights error: {e}")
        except Exception as e:
            print(f"[Apify] Failed to fetch dataset: {e}")

    return results

def main():

    scraper_results = run_scraper()
    pd.DataFrame(scraper_results).to_csv("data/raw/nil_valuations_raw.csv", index=False)

if __name__ == "__main__":
    main()