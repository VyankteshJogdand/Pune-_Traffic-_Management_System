import pandas as pd
import folium  #Create interactive maps in Python.

# Load the dataset
import os

file_path = os.path.join("data", "pune_traffic_data.csv")
df = pd.read_csv(file_path)

# Normalize column names (lowercase + remove spaces)
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print("✅ Columns after cleaning:", df.columns.tolist())

# Create a map centered around Pune
pune_map = folium.Map(location=[18.5204, 73.8567], zoom_start=12)

# Define color mapping
def get_color(traffic_level):
    if traffic_level.lower() == "low":
        return "green"
    elif traffic_level.lower() == "medium":
        return "yellow"
    else:
        return "red"

# Coordinates of major Pune locations
location_coords = {
    "Katraj": (18.4529, 73.8669),
    "Hadapsar": (18.5089, 73.9260),
    "Swargate": (18.5018, 73.8636),
    "Kothrud": (18.5074, 73.8077),
    "Shivajinagar": (18.5308, 73.8475),
    "Hinjewadi": (18.5912, 73.7389),
    "Wakad": (18.5975, 73.7898),
    "Baner": (18.5590, 73.7868),
    "Aundh": (18.5610, 73.8070),
    "Pimpri": (18.6298, 73.7997)
}

# Plot markers using location names
for _, row in df.iterrows():
    location = row["location"]

    if location not in location_coords:
        continue

    lat, lon = location_coords[location]

    folium.CircleMarker(
        location=(lat, lon),
        radius=7,
        color=get_color(row["traffic_level"]),
        fill=True,
        fill_color=get_color(row["traffic_level"]),
        fill_opacity=0.7,
        popup=f"{location} - {row['traffic_level']}"
    ).add_to(pune_map)

os.makedirs("data", exist_ok=True)

heatmap_file = os.path.join("data", "traffic_heatmap.html")
pune_map.save(heatmap_file)

print(f"✅ Heatmap saved to {heatmap_file}")