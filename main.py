import os
# 美食汇 · 闹钟: a one-line alarm clock review
line = "★★★★★ Woke me up so aggressively I apologized to it, then set three more alarms just to feel in control again."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(line)
