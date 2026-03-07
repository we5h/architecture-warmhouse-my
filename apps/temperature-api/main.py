from fastapi import FastAPI, Query
import random
from typing import Optional

SENSOR_TO_LOCATION = {'1': 'Living Room', '2': 'Bedroom', '3': 'Kitchen'}
LOCATION_TO_SENSOR = {'Living Room': '1', 'Bedroom': '2', 'Kitchen': '3'}

app = FastAPI(title='Temperature API')


@app.get('/temperature')
async def get_temperature(
        location: Optional[str] = Query(default=''),
        sensor_id: Optional[str] = Query(default='', alias='sensorID')
):
    """
    Returns random temperature value for specified location or sensor.
    Temperature range: -20°C to 50°C with 0.1 precision
    """

    if not location:
        location = SENSOR_TO_LOCATION.get(sensor_id, 'Unknown')

    if not sensor_id:
        sensor_id = LOCATION_TO_SENSOR.get(location, '0')

    temperature = round(random.uniform(-20, 50), 1)

    return {
        'location': location,
        'sensorID': sensor_id,
        'temperature': temperature,
        'unit': 'celsius'
    }
