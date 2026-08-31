from src.server.main import app


@app.get(
    "/healtz",
    summary="Check if the server is alive",
)
def healtz() -> str:
    return "CityAPI v1"
