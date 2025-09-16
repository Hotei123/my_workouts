import re
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def extract_data_from_file(filename):
    # Read file
    with open(filename, "r", encoding="utf-8") as f:
        text = f.read()
    
    # Regex to capture date and body weight
    pattern = re.compile(r"(\d{2}/\d{2}/\d{4}), body weight:\s*([\d.]+)\s*kg")
    data = [(date, float(weight)) for date, weight in pattern.findall(text)]
    
    # Convert to DataFrame for easy sorting
    df = pd.DataFrame(data, columns=["Date", "Weight"])
    df["Date"] = pd.to_datetime(df["Date"], format="%d/%m/%Y")
    df = df.sort_values("Date")
    
    return df

def plot_body_weight(df, save_path):
    plt.figure(figsize=(12, 6))
    plt.plot(df["Date"], df["Weight"], marker="o", linestyle="-", color="blue", label="Body Weight")

    # Add horizontal lines for min and max
    min_w = df["Weight"].min()
    max_w = df["Weight"].max()
    plt.axhline(min_w, color="green", linestyle="--", linewidth=1, label=f"Min: {min_w} kg")
    plt.axhline(max_w, color="red", linestyle="--", linewidth=1, label=f"Max: {max_w} kg")

    plt.title("Body Weight Over Time", fontsize=14)
    plt.xlabel("Date", fontsize=12)
    plt.ylabel("Body Weight (kg)", fontsize=12)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()

    # Save PNG
    plt.savefig(save_path, dpi=300)
    plt.show()
    print(f"Plot saved as: {save_path}")

if __name__ == "__main__":
    filename = "workouts.txt"   # replace with your file path
    df = extract_data_from_file(filename)
    print(df)  # show extracted and sorted data

    # Save PNG in the same directory as workouts.txt
    save_path = Path(filename).with_name("weight_progress.png")
    plot_body_weight(df, save_path)
