# Databricks notebook source
import time

notebooks = [
    "01_BRONZE_Ingestion",
    "02_SILVER_Cleaned_Events",
    "03_SILVER_Sessions",
    "04_GOLD_Content_Performance",
    "05_GOLD_User_Engagement",
    "06_GOLD_Technical_Quality",
    "07_GOLD_Concurrent_Viewers",
    "08_GOLD_Device_Analytics",
    "09_GOLD_Geographic_Analytics",
    "10_GOLD_Trending_Content",
    "11_BATCH_Churn_Analysis",
    "12_BATCH_Retention_Cohorts"
]

current_path = dbutils.notebook.entry_point.getDbutils().notebook().getContext().notebookPath().get()
BASE_PATH = current_path.rsplit('/', 1)[0]

print("🚀 Running all notebooks with 3-minute timeout...")

for i, notebook in enumerate(notebooks, 1):
    print(f"\n📋 {i}/{len(notebooks)}: {notebook}")
    
    try:
        # Run with 180 second (3 minute) timeout
        # After 3 minutes, it will throw a timeout exception and move to next
        dbutils.notebook.run(f"{BASE_PATH}/{notebook}", 240)
        print(f"✅ Completed")
    except Exception as e:
        if "timeout" in str(e).lower():
            print(f"⏱️ Timeout after 3 minutes (expected)")
        else:
            print(f"❌ Error: {e}")
    
    # Stop any lingering streams
    for stream in spark.streams.active:
        stream.stop()

print("\n✅ Done!")
