# Dataset documentation

- Source: `taxis.csv` from the seaborn-data repository (https://github.com/mwaskom/seaborn-data)
- Content: New York City taxi trips, mainly March 2019
- Size: 6,433 rows, 14 columns (6,198 rows after cleaning)

| Column | Meaning |
|---|---|
| pickup, dropoff | Start and end time |
| passengers | Passenger count |
| distance | Miles |
| fare, tip, tolls, total | US dollars |
| color | Taxi type (yellow or green) |
| payment | Cash or credit card |
| pickup_zone, dropoff_zone | Taxi zone |
| pickup_borough, dropoff_borough | Borough |

Added during cleaning: minutes, hour, tip_pct.
