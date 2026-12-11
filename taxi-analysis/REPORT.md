# Findings report

## Cleaning
235 of 6,433 rows were removed (missing values, zero distance or passengers, implausible duration), leaving 6,198.

## Findings
1. Demand peaks from 17:00 to 19:00 (18:00 is highest, 410 trips) and is lowest from 03:00 to 05:00.
2. The median trip is 1.67 miles, 11 minutes and a $9.50 fare. The mean fare ($12.89) is higher because of a few long trips.
3. Fare is strongly correlated with distance (r = 0.97) and duration (r = 0.91).
4. Manhattan has 5,123 of 6,198 pickups (about 83%). Its trips are the shortest (median 1.50 miles); Queens trips are the longest (median 6.44 miles).
5. Credit card tips average 23.8% of fare. Cash tips show as zero, which suggests they are not recorded, not that cash riders never tip.

## Conclusions
Taxi supply matters most in Manhattan and in the early evening. Tipping analysis should use card payments only.

## Limitations
The data covers about one month and is a small sample, so it does not show seasonal patterns.

## Visualizations
![](figures/1_trips_by_hour.png)
![](figures/2_fare_distribution.png)
![](figures/3_distance_vs_fare.png)
![](figures/4_trips_by_borough.png)
![](figures/5_tip_by_payment.png)
