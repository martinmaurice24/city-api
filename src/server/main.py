from typing import Annotated

from fastapi import FastAPI, Query

from src.server.dto import CityDataOption, CityDetail, CitySearchResponse, Error

app = FastAPI()


@app.get(
    "/healtz",
    summary="Check if the server is alive",
)
def healtz() -> str:
    return "CityAPI v1"


@app.get(
    "/cities",
    response_model=CitySearchResponse,
    responses={
        400: {"model": Error},
        404: {"model": Error},
        500: {"model": Error},
        503: {"model": Error},
    },
    tags=["Cities"],
    summary="Search for cities",
)
def search_cities(
    term: Annotated[str | None, Query(min_length=1)] = None,
    country: Annotated[str | None, Query(pattern=r"^[A-Z]{2}$")] = None,
) -> CitySearchResponse: ...


@app.get(
    "/cities/{city_id}",
    response_model=CityDetail,
    responses={
        400: {"model": Error},
        404: {"model": Error},
        500: {"model": Error},
        503: {"model": Error},
    },
    tags=["Cities"],
    summary="Get city details",
)
def get_city(
    city_id: int,
    data: list[CityDataOption] | None = None,
) -> CityDetail: ...
