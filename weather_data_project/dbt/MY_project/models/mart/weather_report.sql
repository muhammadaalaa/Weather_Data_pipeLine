{{
    config(
        materialized='table',
        unique_key='id'
    )
}}

SELECT * 
from {{ ref('stg_weather_data') }}