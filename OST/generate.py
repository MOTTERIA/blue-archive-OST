import json
import os
from jinja2 import Environment, FileSystemLoader

env = Environment(loader=FileSystemLoader("templates"))
template = env.get_template("ost.html")

with open("data.json", encoding="utf-8") as f:
    data = json.load(f)

print(type(data))

os.makedirs("output", exist_ok=True)

for song in [data]:
    if isinstance(song, dict):
        if "loop" not in song:
            song["loop"] = None

    # usage整理（今までのやつそのまま）
    for u in song.get("usage", []):
        if "items" in u:
            grouped = {}
            current_arc = None

            for item in u["items"]:

                if "編" in item:
                    arc = item.split("編")[0] + "編"
                    text = item.replace(arc, "").strip()
                    current_arc = arc

                elif ":" in item:
                    arc = current_arc
                    text = item

                else:
                    arc = item.strip()
                    current_arc = arc
                    if arc not in grouped:
                        grouped[arc] = []
                    continue

                if arc not in grouped:
                    grouped[arc] = []

                grouped[arc].append(text)

            u["arcs"] = [
                {"arc": k, "items": v}
                for k, v in grouped.items()
            ]

    html = template.render(song=song)

    with open(f"output/{song['id']}.html", "w", encoding="utf-8") as f:
        f.write(html)

print("生成完了🔥")