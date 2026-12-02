import json
from urllib.request import urlopen

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.widgets import Button

url = "https://drive.google.com/uc?export=download&id=1-kvj2Ore88PGzZ9J7_lPBOvNf5C1ohpQ"

with urlopen(url) as response:
    data = json.load(response)

df = pd.DataFrame(data)
df = df.dropna(subset=["fare", "trip_miles"]).copy()
df["fare"] = pd.to_numeric(df["fare"])
df["trip_miles"] = pd.to_numeric(df["trip_miles"])
df = df.dropna(subset=["fare", "trip_miles"])

print(f"Fare and trip miles correlation: {df['fare'].corr(df['trip_miles']):.2f}")
print(f"Trips with zero miles and a positive fare: {((df['trip_miles'] == 0) & (df['fare'] > 0)).sum()}")

fig, ax = plt.subplots()
fig.subplots_adjust(bottom=0.25)
plot_index = 0


def show_plot():
    ax.clear()
    plt.sca(ax)
    if plot_index == 0:
        plt.scatter(df["fare"], df["trip_miles"])
        ax.set_title("Fare vs. Trip Miles: Scatter")
    elif plot_index == 1:
        plt.plot(df["fare"], df["trip_miles"], linestyle="none", marker=".")
        ax.set_title("Fare vs. Trip Miles: Plot")
    else:
        plt.plot(df["fare"], df["trip_miles"], linestyle="none",
                 marker="v", color="cyan", alpha=0.2)
        ax.set_title("Fare vs. Trip Miles: Styled Plot")
    ax.set_xlabel("Fare")
    ax.set_ylabel("Trip Miles")
    fig.canvas.draw_idle()


def change_plot(step):
    global plot_index
    plot_index = max(0, min(2, plot_index + step))
    show_plot()


previous_button = Button(fig.add_axes([0.3, 0.05, 0.16, 0.075]), "Previous")
next_button = Button(fig.add_axes([0.54, 0.05, 0.16, 0.075]), "Next")
previous_button.on_clicked(lambda event: change_plot(-1))
next_button.on_clicked(lambda event: change_plot(1))

show_plot()
plt.show()
