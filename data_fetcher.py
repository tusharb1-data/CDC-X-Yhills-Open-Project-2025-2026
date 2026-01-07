#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import os
import requests
import pandas as pd
from tqdm import tqdm

API_KEY = "PASTE_YOUR_API_KEY"
ZOOM = 18
SIZE = "256x256"
MAPTYPE = "satellite"

OUT_DIR = "images"
os.makedirs(OUT_DIR, exist_ok=True)

def fetch(lat, lon, idx):
    url = (
        "https://maps.googleapis.com/maps/api/staticmap?"
        f"center={lat},{lon}"
        f"&zoom={ZOOM}"
        f"&size={SIZE}"
        f"&maptype={MAPTYPE}"
        f"&key={API_KEY}"
    )
    r = requests.get(url)
    if r.status_code == 200:
        with open(f"{OUT_DIR}/{idx}.png", "wb") as f:
            f.write(r.content)

df = pd.read_csv("train(1)(train(1)).csv")

for i, row in tqdm(df.iterrows(), total=len(df)):
    fetch(row["lat"], row["long"], i)


# In[ ]:




