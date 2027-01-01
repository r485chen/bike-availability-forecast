# Data dictionary

## station_status
One row per station. Live bike and dock counts.

| Field | Meaning |
| --- | --- |
| station_id | ID used to match a station across feeds. |
| num_bikes_available | Number of bikes that can be rented right now. |
| num_bikes_disabled | Number of bikes that can't be rented right now. |
| num_docks_available | Number of empty docks where a bike can be returned right now |
| num_docks_disabled | Number of docks that cannot be used right now |
| is_installed | 1 if the station is installed on the street, 0 if it is not |
| is_renting | 1 if the station is currently allowing rentals, 0 if not |
| is_returning | 1 if the station is currently accepting returns, 0 if not |
| last_reported | Last time this station reported its status, as epoch seconds in UTC |
| vehicle_types_available | List of bike counts by vehicle type, such as classic bikes and e-bikes |
| num_ebikes_available | Number of electric bikes available. |

## station_information
One row per station, with the station name, location, and dock capacity.

| Field | Meaning |
| --- | --- |
| station_id | ID used to match a station across feeds. |
| name | Public station name |
| short_name | Shorter station code |
| lat | Latitude of the station |
| lon | Longitude of the station |
| capacity | Total number of docks at the station |
| region_id | ID of the region this station belongs to |
| is_charging | Whether the station has charging |



## Open-Meteo hourly weather
One row per hour for one NYC coordinate.

| Field | Meaning |
| --- | --- |
| time | Hour of the reading, in America/New_York |
| temperature_2m | Air temperature at 2 meters above ground, in °C |
| precipitation | Rain, snow, and showers in that hour, in mm |
| wind_speed_10m | Wind speed at 10 meters above ground, in km/h |




## Oddities
Some stations have is_installed: 0, which means the station is not currently installed.
Some stations have last_reported of 86400, which is 1970-01-02 00:00:00 UTC, not a real report time.
Last_reported is epoch seconds in UTC. A normal value such as 1798707715 is 2026-12-31 09:01:55 UTC.
Station names, capacity, and coordinates live in station_information, not in station_status.
Station_id values are not all the same format. Some are UUIDs, and some are long numbers.
Some stations have capacity: 0.
