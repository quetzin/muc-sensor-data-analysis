import parser_data
from plot_data import plot_data
import matplotlib.pyplot as plt






def plot_individual(data, title):
    """Plot individual dataset with proper labels"""
    plt.figure(figsize=(12, 8))
    plt.title(title)
    plt.plot([row[0] for row in data],[row[1] for row in data], label="Linear Acceleration X (m/s²)", linewidth=0.8)
    plt.plot([row[0] for row in data],[row[2] for row in data], label="Linear Acceleration Y (m/s²)", linewidth=0.8)
    plt.plot([row[0] for row in data],[row[3] for row in data], label="Linear Acceleration Z (m/s²)", linewidth=0.8)
    plt.xlabel('Time (s)')
    plt.ylabel('Acceleration (m/s²)')
    plt.legend(loc='upper right')
    plt.grid(True, alpha=0.3)
    plt.show()


def plot_comparison(data1, data2, title1="Dataset 1", title2="Dataset 2"):
    """Plot both datasets side by side for comparison"""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))
    
    # Plot first dataset
    ax1.plot([row[0] for row in data1],[row[1] for row in data1], label="Linear Acceleration X (m/s²)", linewidth=0.8)
    ax1.plot([row[0] for row in data1],[row[2] for row in data1], label="Linear Acceleration Y (m/s²)", linewidth=0.8)
    ax1.plot([row[0] for row in data1],[row[3] for row in data1], label="Linear Acceleration Z (m/s²)", linewidth=0.8)
    ax1.set_title(title1)
    ax1.set_ylabel('Acceleration (m/s²)')
    ax1.legend(loc='upper right')
    ax1.grid(True, alpha=0.3)
    
    # Plot second dataset
    ax2.plot([row[0] for row in data2],[row[1] for row in data2], label="Linear Acceleration X (m/s²)", linewidth=0.8)
    ax2.plot([row[0] for row in data2],[row[2] for row in data2], label="Linear Acceleration Y (m/s²)", linewidth=0.8)
    ax2.plot([row[0] for row in data2],[row[3] for row in data2], label="Linear Acceleration Z (m/s²)", linewidth=0.8)
    ax2.set_title(title2)
    ax2.set_xlabel('Time (s)')
    ax2.set_ylabel('Acceleration (m/s²)')
    ax2.legend(loc='upper right')
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()


def main():
    # Load data from both files
    data1 = parser_data.get_data("walking_steps_1.csv")
    
    data2 = parser_data.get_data("walking_steps_2.csv")
    
    
    # Plot comparison
    plot_comparison(data1, data2, "Walking Steps 1", "Walking Steps 2")


if __name__== "__main__":
  main()

