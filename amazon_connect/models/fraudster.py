from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Fraudster(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="DomainId")
    """The identifier of the domain that contains the fraudster."""

    generated_fraudster_id: Optional[str] = Field(default=UNSET, alias="GeneratedFraudsterId")
    """The service-generated identifier for the fraudster."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp of when Voice ID identified the fraudster."""

    watchlist_ids: Optional[list[str]] = Field(default=UNSET, alias="WatchlistIds")
    """The identifier of the watchlists the fraudster is a part of."""


class FraudsterDict(TypedDict):
    domain_id: NotRequired[str]
    generated_fraudster_id: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    watchlist_ids: NotRequired[list[str]]
