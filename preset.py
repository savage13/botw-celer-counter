#!/usr/bin/env python

import csv

filename = "BotW Locations - AocMainField.Static.mubin.csv"

txt = ["presets:",
       "  _Location:"]
with open(filename, "r") as f:
    reader = csv.reader(f)
    for row in reader:
        count = 1
        if row[0] in ["Great Plateau", "Tanagar Canyon Course"]:
            count = 2
        name = row[0].replace(" ", "").replace("'","")
        txt.append(f"""    {name}:
      presets: _Location<{row[0]},{count}>
      coord: [{row[2]}, {row[3]}, {row[4]}]
""")

with open("locations.yaml","w") as f:
    print("\n".join(txt), file=f)
