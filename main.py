import os

LINE = "Meet Plan Bambi, Santa's backup reindeer: on call since 1939, still waiting for Rudolph to call in sick."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
print(len(LINE))
