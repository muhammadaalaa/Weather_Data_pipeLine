{{
    config(
        materialized='table',
        unique_key='id'
    )
}}

SELECT
    city_name,
    date(Weather_time_Local) as date,
    AVG(TEMPERATURE) AS avg_temperature,
    AVG(WIND_SPEED) AS avg_wind_speed
FROM {{ ref('stg_weather_data') }}
GROUP BY
    city_name,
    date(Weather_time_Local)
    order by
    city_name,
    date(Weather_time_Local)