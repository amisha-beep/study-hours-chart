import csv
import matplotlib.pyplot as plt

days = []
hours = []

with open("hours.csv") as file:
    for row in csv.DictReader(file):
        days.append(row["day"])
        hours.append(float(row["hours"]))

plt.bar(days, hours)
plt.title("Study hours")
plt.savefig("chart.png")
plt.show()