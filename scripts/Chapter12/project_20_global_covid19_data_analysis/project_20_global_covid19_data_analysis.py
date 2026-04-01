"""Global COVID-19 data analysis with \texttt{\it \color{codeblue} pandas} and \texttt{\it \color{codeblue} matplotlib}"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Load the dataset of global confirmed COVID-19 cases.
data_url = (
    "https://raw.githubusercontent.com/CSSEGISandData/COVID-19/master/"
    "csse_covid_19_data/csse_covid_19_time_series/"
    "time_series_covid19_confirmed_global.csv"
)

data = pd.read_csv(data_url)

# Replace missing values with 0 for simplicity.
data = data.fillna(0)

# Remove columns that are not needed for this analysis.
data_cleaned = data.drop(columns=["Province/State", "Lat", "Long"])

# Group the data by country and sum the values across provinces or states.
country_data = data_cleaned.groupby("Country/Region").sum()

# Transpose the table so that dates become the index.
transposed_data = country_data.transpose()

# Convert the index to datetime format.
transposed_data.index = pd.to_datetime(transposed_data.index, format="%m/%d/%y")

# Create the plot.
plt.figure(figsize=(10, 7))

# Plot the data for selected countries with styles distinguishable in black and white.
plt.plot(
    transposed_data["US"],
    linestyle="--",
    linewidth=2,
    color="black",
    label="United States"
)

plt.plot(
    transposed_data["Japan"],
    linestyle="-",
    linewidth=4,
    color="black",
    label="Japan"
)

plt.plot(
    transposed_data["France"],
    linestyle=":",
    linewidth=2.5,
    color="black",
    label="France"
)

plt.title("COVID-19 Confirmed Cases Over Time")
plt.xlabel("Date")
plt.ylabel("Cumulative Confirmed Cases")
plt.legend()

# Improve the formatting of the date axis.
ax = plt.gca()
ax.xaxis.set_major_locator(mdates.YearLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
plt.gcf().autofmt_xdate()

plt.tight_layout()
plt.show()
