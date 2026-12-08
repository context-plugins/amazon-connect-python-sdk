from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .media_concurrency import MediaConcurrency, MediaConcurrencyDict


class RoutingProfilesConcurrencyRequest(SdkBaseModel):
    media_concurrencies: list[MediaConcurrency] = Field(alias="MediaConcurrencies")
    """The channels that agents can handle in the Contact Control Panel (CCP)."""


class RoutingProfilesConcurrencyRequestDict(TypedDict):
    media_concurrencies: list[MediaConcurrencyDict]
