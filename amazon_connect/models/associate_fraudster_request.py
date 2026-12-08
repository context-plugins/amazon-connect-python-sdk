from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssociateFraudsterRequest(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain that contains the fraudster."""

    watchlist_id: str = Field(alias="WatchlistId")
    """The identifier of the watchlist you want to associate with the fraudster."""

    fraudster_id: str = Field(alias="FraudsterId")
    """The identifier of the fraudster to be associated with the watchlist."""


class AssociateFraudsterRequestDict(TypedDict):
    domain_id: str
    watchlist_id: str
    fraudster_id: str
