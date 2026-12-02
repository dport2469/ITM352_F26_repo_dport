import json
from urllib.request import urlopen

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.widgets import Button

url = "https://drive.google.com/uc?export=download&id=1-kvj2Ore88PGzZ9J7_lPBOvNf5C1ohpQ"

with urlopen(url) as response:
    data = json.load(response)

float_values = [float(trip["trip_miles"]) for trip in data]

df = pd.DataFrame(data)
df["tips"] = pd.to_numeric(df["tips"])
df = df.dropna()
tip_totals = df.groupby("payment_type")["tips"].sum()

fig, ax = plt.subplots()
fig.subplots_adjust(bottom=0.3)


def show_plot(index):
    ax.clear()
    if index == 0:
        ax.hist(float_values, bins=30, edgecolor="black")
        ax.set_title("Trip Miles Histogram")
        ax.set_xlabel("Trip Miles")
        ax.set_ylabel("Frequency")
    else:
        ax.bar(tip_totals.index, tip_totals.values, edgecolor="black")
        ax.set_title("Total Tips by Payment Method")
        ax.set_xlabel("Payment Method")
        ax.set_ylabel("Total Tips")
        ax.tick_params(axis="x", labelrotation=45)
    fig.canvas.draw_idle()


previous_button = Button(fig.add_axes([0.3, 0.05, 0.16, 0.075]), "Previous")
next_button = Button(fig.add_axes([0.54, 0.05, 0.16, 0.075]), "Next")
previous_button.on_clicked(lambda event: show_plot(0))
next_button.on_clicked(lambda event: show_plot(1))

show_plot(0)
plt.show()
