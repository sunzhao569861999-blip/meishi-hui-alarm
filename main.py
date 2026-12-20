import os
# 美食汇 · 闹钟: a one-line alarm clock review
# Revised: "saluted it" sells the drill-sergeant energy in two words.
line = "★★★★★ Screamed me awake so hard I apologized, saluted it, then set three backup alarms just to pretend I was in control."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(line)
