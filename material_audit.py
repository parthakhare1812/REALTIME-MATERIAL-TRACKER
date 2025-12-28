import time
from ultralytics import YOLO

model = YOLO('models/construction_materials_v1.pt')

# In-memory store for tracking (In production, use PostgreSQL/InfluxDB)
inventory_log = {
    "rebar_bundles": {"current": 45, "consumed_today": 0},
    "timber_pallets": {"current": 12, "consumed_today": 0}
}

def monitor_site(frame):
    results = model(frame)
    counts = results[0].boxes.cls.unique(return_counts=True)
    
    # Logic to detect 'Burn Rate'
    # If count decreases in 'Storage Zone' but no delivery was logged
    # it is marked as 'Consumed' or 'Potential Theft'
    update_dashboard(counts)

def calculate_burn_rate(material_id, history_7_days):
    # Burn Rate = Total Consumed / Number of Days
    avg_daily_use = sum(history_7_days) / 7
    days_left = inventory_log[material_id]['current'] / avg_daily_use
    return days_left