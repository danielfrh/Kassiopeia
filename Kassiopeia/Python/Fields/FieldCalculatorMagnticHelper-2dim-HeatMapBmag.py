import sys
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib.ticker import StrMethodFormatter

dateipfad1 = sys.argv[1]

# "Id" mit aufnehmen, da es als index_col verwendet wird
titles = ["Id", "x", "y", "z", "Bx", "By", "Bz", "Bmag"]

df1 = pd.read_csv(
    dateipfad1,
    sep=r"\s+",  # ggf. auf '\t' ändern, falls es echte Tabs sind
    header=0,
    index_col="Id",
    usecols=titles,
    dtype={
        "Id": np.int64,
        "x": float,
        "y": float,
        "z": float,
        "Bx": float,
        "By": float,
        "Bz": float,
        "Bmag": float,
    },
)
print(df1)

# 3. DataFrame in ein Pivot-Format bringen (X und Y als Achsen, Magnetfeld als Werte)
pivot_df = df1.pivot(index="y", columns="x", values="Bmag")

# 4. Heatmap mit Seaborn erstellen
plt.figure(figsize=(6, 5))
sns.heatmap(
    pivot_df, annot=False, cmap="viridis", fmt=".2f", cbar_kws={"label": "Bmag"}
)
ax = sns.heatmap(
    pivot_df, annot=False, cmap="viridis", fmt=".2f", cbar_kws={"label": "Bmag"}
)
ax.xaxis.set_major_formatter(StrMethodFormatter("{x:.2f}"))
ax.yaxis.set_major_formatter(StrMethodFormatter("{x:.2f}"))

cbar_kws={"label": "Bmag", "format": "%.2f"}



# 5. Diagramm anpassen und anzeigen
plt.title("Magnetfeld Heatmap nach kartesischen Koordinaten")
plt.xlabel("X-Koordinate")
plt.ylabel("Y-Koordinate")
plt.tight_layout()

plt.savefig("magnetfeld_heatmap.png", dpi=300)
plt.show()

#Erklärung der Schritte:
#Einlesen mit Pandas (pd.read_csv):
#skiprows=1 ignoriert die erste Zeile der Datei (die 4), da diese lediglich die Anzahl der Messpunkte angibt.
#delim_whitespace=True sorgt dafür, dass die durch Leerzeichen getrennten Spalten korrekt erkannt werden.
#Spaltenzuweisung: Die Spalten werden mit aussagekräftigen Namen versehen (x, y, z, magnetfeld).
#Pivotieren (df.pivot): Seaborn-Heatmaps benötigen eine Matrix-Struktur, bei der die Zeilen und Spalten den Koordinaten
#und die Zelleninhalte den Messwerten entsprechen.
#Visualisierung (sns.heatmap):
#annot=True zeigt die konkreten Magnetfeldwerte direkt in den Feldern an.
#cmap='viridis' sorgt für eine moderne, leicht ablesbare Farbpalette.
#Falls du noch weitere Koordinaten oder eine höhere Auflösung hast, skaliert dieses Skript automatisch mit!

#https://www.geeksforgeeks.org/python/display-the-pandas-dataframe-in-heatmap-style/
#https://stackoverflow.com/questions/68325430/plotting-a-heatmap-using-csv-file-data-in-python