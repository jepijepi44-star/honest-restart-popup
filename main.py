import os

LINE = "Restart Required to Install Updates. We waited until you had 40 unsaved tabs, a half-written email, and 3 minutes to your deadline — because your work was never the priority. [Restart Now]"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
