def generate_insights(vote_counts, vote_percentage):
    winner = vote_counts.idxmax()

    print("\n--- INSIGHTS ---")
    print("Vote Percentage:\n", vote_percentage)
    print(f"\nMost Preferred Product: {winner}")