import matplotlib.pyplot as plt

def create_visuals(vote_counts, region_analysis):
    
    # Bar chart
    plt.figure()
    vote_counts.plot(kind="bar")
    plt.title("Vote Count")
    plt.savefig("outputs/bar_chart.png")

    # Pie chart
    plt.figure()
    vote_counts.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Vote Share")
    plt.ylabel("")
    plt.savefig("outputs/pie_chart.png")

    # Region chart
    region_analysis.plot(kind="bar", stacked=True)
    plt.title("Region-wise Distribution")
    plt.savefig("outputs/region_chart.png")

    plt.show()