import pandas as pd

def clean_data(file_path="data/poll_data.csv"):
    df = pd.read_csv(file_path)

    # Remove missing values
    df.dropna(inplace=True)

    # Convert Date column
    df["Date"] = pd.to_datetime(df["Date"])

    print("Data cleaned successfully!")
    return df