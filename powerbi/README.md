# New York noise at night, in Power BI

Three tables, all in `data/`:

- `reports_by_hexagon_and_hour.csv`: a row for each hexagon and hour.
- `hexagons.csv`: a row for each hexagon, with its middle.
- `columbus_circle_saturdays_8pm.csv`: a row for each Saturday of 2025.

## Load them

1. **Get data, Text/CSV**, and pick each file.
2. Relate `reports_by_hexagon_and_hour[hexagon]` to `hexagons[hexagon]`.
3. The hours sort by name with Saturday before Sunday, which is their order in time.
4. A **Map** with `middle_lat`, `middle_lng` and `reports_an_hour` as the bubble size, and a slicer on `hour_of_week`, shows where the reports come from through the night.
5. A **Clustered column chart** of `date` by `about_helicopters` shows how few Saturdays make up the Columbus Circle figure.

## Measures

```
Reports an hour = SUM ( reports_by_hexagon_and_hour[reports_an_hour] )
Helicopter share = DIVIDE ( SUM ( columbus_circle_saturdays_8pm[about_helicopters] ), SUM ( columbus_circle_saturdays_8pm[noise_reports] ) )
```

With the slicer on `Sat 23:00`, `Reports an hour` reads 325.4. `Helicopter share` reads 0.86.
