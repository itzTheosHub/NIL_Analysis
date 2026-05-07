import psycopg2
import pandas as pd
import os
from dotenv import load_dotenv



def connect():

    load_dotenv()
    
    connection = None
    try:
        connection = psycopg2.connect(
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            database=os.getenv("DB_NAME")
        )
        print("Connection to PostgreSQL successful")
        return connection

    except Exception as e:
        print(f"Error while connecting to PostgreSQL: {e}")
        return None

def load(conn, results):
    results_df = pd.read_csv(results)

    cursor = conn.cursor()

    for _, row in results_df.iterrows():
        cursor.execute("""  
            INSERT INTO athletes (name, school, sport, position, instagram_handle, social_score, avg_likes, avg_comments, ppg, rpg, apg, predicted_nil)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (row["name"], row["school"], row["sport"], row["position"], row["instagram_handle"], row["social_score"], row["avg_likes"], row["avg_comments"],row["ppg"], row["rpg"], row["apg"], row["predicted_nil"]))
    conn.commit()
    conn.close()


def main():

    conn = connect()

    if conn:
        load(conn, "data/processed/results.csv")
        

if __name__ == "__main__":
    main()