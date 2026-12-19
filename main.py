import os

LINE = "Prod Is Down (the rollback rolled back, then paged its own author)"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
