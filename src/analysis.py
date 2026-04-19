import pandas as pd

def perform_analysis(df):
    # Vote count
    vote_counts = df["Answer"].value_counts()

    # Percentage
    vote_percentage = (vote_counts / len(df)) * 100

    # Region-wise
    region_analysis = pd.crosstab(df["Region"], df["Answer"])

    return vote_counts, vote_percentage, region_analysis