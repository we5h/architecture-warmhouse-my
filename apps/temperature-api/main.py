from fastapi import FastAPI, Query
import random
import logging

app = FastAPI(title='Temperature API')


@app.get('/temperature')
async def get_temperature(location: str = Query()):
    """
    Returns random temperature value for specified location.
    Temperature range: -20°C to 50°C with 0.1 precision
    """
    temperature = round(random.uniform(-20, 50), 1)

    logging.info(f'Generated temperature {temperature}°C for location: {location}')

    return {
        'location': location,
        'temperature': temperature,
        'unit': 'celsius'
    }
