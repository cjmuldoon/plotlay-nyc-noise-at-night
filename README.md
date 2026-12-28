# New York noise at night

On an average Saturday of 2025 at 8 pm, the area by Columbus Circle has more noise reports than any other in New York: 3.0 an hour, **86%** of them about helicopters. By 11 pm the Lower East Side has the most, **3.7** an hour.

**The showcase, with the video:** [getplotlay.com/showcase/nyc-noise-at-night](https://www.getplotlay.com/showcase/nyc-noise-at-night/)

![The Lower East Side at 11 pm in Plotlay's 3D view, its streets lit by the number of noise reports](visuals/lower-east-side-11pm.jpg)

In the pictures, brighter means more reports, and half as many reports show a quarter as bright.

## Hour by hour

| Saturday | Reports an hour, whole city | The area with the most | Reports an hour there |
|---|---:|---|---:|
| 8 pm | 153 | By Columbus Circle | 3.0 |
| 9 pm | 202 | Washington Heights | 2.8 |
| 10 pm | 307 | Washington Heights | 3.5 |
| 11 pm | 325 | Lower East Side | 3.7 |

11 pm on Saturday is the busiest hour of the week. The next areas at that hour are Hamilton Heights (3.5), Williamsburg (3.4) and Washington Heights (3.3).

| 8 pm | 11 pm |
|---|---|
| ![The five boroughs at 8 pm](visuals/city-8pm.jpg) | ![The five boroughs at 11 pm](visuals/city-11pm.jpg) |

## Files

| File | What |
|---|---|
| `data/reports_by_hexagon_and_hour.csv` | 959 hexagons, each hour from Saturday noon to Sunday 11 am: reports an hour |
| `data/hexagons.csv` | Each hexagon's middle and outline |
| `data/columbus_circle_saturdays_8pm.csv` | The 52 Saturdays at 8 pm by Columbus Circle (hexagon H-4_8) |
| `data/python_check.txt` | What the Python check printed |
| `python/check.py` | Works out the figures again from the year's reports, without Plotlay |
| `powerbi/README.md` | A Power BI guide |

The year's 611,655 reports and the whole week are in [plotlay-nyc-noise](https://github.com/cjmuldoon/plotlay-nyc-noise).

## Check it yourself

```
python3 python/check.py noise_reports_2025.csv.gz
```

It needs only Python 3 and [the year's reports](https://github.com/cjmuldoon/plotlay-nyc-noise/tree/main/data/reports) (9.7 MB).

## Read it carefully

- These are reports made to 311. They count who reports and when, and do not measure how loud it was.
- An average Saturday. The 136 helicopter reports by Columbus Circle at 8 pm came on 20 of the 52 Saturdays, at most 23 in one evening. On 33 of the 52 the area had one noise report or none in that hour. Without its three busiest Saturdays it still has the most in the city, 2.2 an hour. At any hour of the day, helicopters were reported there on 44 of the 52.
- The hexagons are about 1 km across. Nothing here says which street or building a report was about.
- Repeats from one address about the same kind of noise in the same clock hour count once. One address made 115,364 requests in the year.

## Licence and credits

Code MIT, data CC BY 4.0. Reports and building footprints: NYC Open Data. Streets and water in the pictures: © OpenStreetMap contributors, ODbL. See `NOTICE`.
