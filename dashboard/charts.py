import plotly.express as px
import pandas as pd


def nil_by_player(filtered_df):
    title = "Predicted NIL by Player"
    labels = {"predicted_nil": "Predicted NIL ($)", "name": "Player"}
    color_discrete_map={"uc": "red", "osu": "gray"}
    
    fig = px.bar(filtered_df, x="name",y="predicted_nil", color = "school", color_discrete_map=color_discrete_map, title=title, labels=labels)
    
    return fig

def average_comparison(filtered_df):
    avg_df = filtered_df.groupby("school")["predicted_nil"].mean().reset_index()
    fig = px.bar(avg_df, x="school", y="predicted_nil", color="school")
    return fig


