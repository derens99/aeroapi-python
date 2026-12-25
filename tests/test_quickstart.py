"""Run the published quick start with a simulated FlightAware response."""

from pathlib import Path
from unittest.mock import patch


def test_airport_quickstart(monkeypatch, capsys):
    readme = (Path(__file__).resolve().parents[1] / "README.md").read_text(encoding="utf-8")
    example = readme.split("```python\n", 1)[1].split("\n```", 1)[0]
    monkeypatch.setenv("AEROAPI_KEY", "offline-test")
    with patch("requests.Session.request") as request:
        request.return_value.json.return_value = {"airport_code": "KLAX"}
        exec(compile(example, "README.md", "exec"), {})
    request.assert_called_once()
    assert request.call_args.args == (
        "GET",
        "https://aeroapi.flightaware.com/aeroapi/airports/KLAX",
    )
    assert "KLAX" in capsys.readouterr().out
