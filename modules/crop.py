import csv
import os

def recommend_crop(season, soil_type, irrigation):
    recommendations = []

    # data/crops.csv ka absolute path (safe)
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # farm_detect/
    csv_path = os.path.join(base_dir, "data", "crops.csv")

    try:
        with open(csv_path, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if (
                    row["season"].strip().lower() == season.strip().lower()
                    and row["soil_type"].strip().lower() == soil_type.strip().lower()
                    and row["irrigation"].strip().lower() == irrigation.strip().lower()
                ):
                    recommendations.append(row["crop"])
    except Exception as e:
        # Debug info show kar do
        return [f"Error reading data file: {e}", f"Looking for: {csv_path}"]

    if not recommendations:
        return ["No exact match found. Try: loamy + medium / low / high"]

    return recommendations