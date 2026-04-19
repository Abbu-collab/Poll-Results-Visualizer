from src.data_generator import generate_data
from src.data_cleaning import clean_data
from src.analysis import perform_analysis
from src.visualization import create_visuals
from src.insights import generate_insights

def main():
    # Step 1: Generate data
    generate_data()

    # Step 2: Clean data
    df = clean_data()

    # Step 3: Analysis
    vote_counts, vote_percentage, region_analysis = perform_analysis(df)

    # Step 4: Visualization
    create_visuals(vote_counts, region_analysis)

    # Step 5: Insights
    generate_insights(vote_counts, vote_percentage)

if __name__ == "__main__":
    main()