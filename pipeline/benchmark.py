import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score


def load_training(nil_valuations_path):
    # input a trianing dataset with nil valuations
    # drop invalid inputs
    df = pd.read_csv(nil_valuations_path)
    df = df.dropna(subset=["ppg", "rpg", "apg", "nilValue"])
    return df

def train_model(training_df):
    X = training_df[["ppg", "rpg", "apg"]]
    y = training_df["nilValue"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = LinearRegression()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    print(f"MAE: {mean_absolute_error(y_test, y_pred):,.0f}")
    print(f"R^2: {r2_score(y_test, y_pred):,.2f}")

    return model

def predict_nil(model, athletes_data):
    # loads athletes_engineered.csv rund the model on it and predicts nil
    OH_athletes_df = pd.read_csv(athletes_data)
    predicted_nil = model.predict(OH_athletes_df[["ppg", "rpg", "apg"]])
    OH_athletes_df["predicted_nil"] = predicted_nil
    return OH_athletes_df

    
def main():
    nil_valuations_train = load_training("data/processed/nil_valuations_clean.csv")
    nil_model = train_model(nil_valuations_train)
    results_df = predict_nil(nil_model, "data/processed/athletes_engineered.csv")

    results_df.to_csv("data/processed/results.csv")

if __name__ == "__main__":
    main()