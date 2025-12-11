{{
    config(
        materialized='table',
        unique_key='id'
    )
}}

with source as (
    SELECT *
    FROM {{ source('weather_data','weather_records') }}
),

Rm_Dup as (
    SELECT
    * ,
    ROW_NUMBER() OVER (PARTITION BY id ORDER BY INSRTED_AT) as row_num
    FROM source
)


SELECT  
    id,
    city_name,
    TEMPERATURE,
    WIND_SPEED,
    TIME as Weather_time_Local,
    (INSRTED_AT +(UTC_OFFSET || 'hours')::interval) as inserted_at_local
FROM Rm_Dup
where row_num = 1
