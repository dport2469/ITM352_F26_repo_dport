import json
from urllib.request import urlopen

import matplotlib.pyplot as plt

url = "https://drive.google.com/uc?export=download&id=1-kvj2Ore88PGzZ9J7_lPBOvNf5C1ohpQ"

with urlopen(url) as response:
    data = json.load(response)

float_values = [float(trip["trip_miles"]) for trip in data]

#  Create a histogram from the trip miles data found in the file. Use trip miles as the X axis and frequency as the Y axis.
plt.hist(float_values, bins=30, edgecolor='black')
plt.title("Trip Miles Histogram")
plt.xlabel("Trip Miles")
plt.ylabel("Frequency")
plt.show()
