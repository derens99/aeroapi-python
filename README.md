# AeroAPI Python

[![Tests](https://github.com/derens99/aeroapi-python/actions/workflows/tests.yml/badge.svg)](https://github.com/derens99/aeroapi-python/actions/workflows/tests.yml)

A Python client for [FlightAware AeroAPI](https://flightaware.com/aeroapi).
Look up airports, flights, operators and historical flight data.

## Install the source version

The example below targets this repository. The older package on PyPI has a different version history.

```sh
uv add "aeroapi-python @ git+https://github.com/derens99/aeroapi-python.git@main"
```

## Look up an airport

Set `AEROAPI_KEY` in your environment. Running the example sends one request
to FlightAware and may count toward your plan usage.

```python
import os

from aeroapi_python.AeroAPI import AeroAPI

client = AeroAPI(os.environ["AEROAPI_KEY"])
try:
    airport = client.airports.get_airport("KLAX")
    if airport is None:
        raise RuntimeError("FlightAware did not return an airport")
    print(airport)
finally:
    client.api_caller.session.close()
```

See the [airport methods](src/aeroapi_python/Airports.py) for arrivals,
departures, nearby airports and weather. The [examples](examples/) also cover
flights, history and operators.

## Run the offline tests

From a checkout, run `uv sync --locked --group dev` and `uv run pytest`.
The tests mock HTTP and require no account or API key.

[MIT license](LICENSE.txt) · [Deren Singh](https://github.com/derens99)
