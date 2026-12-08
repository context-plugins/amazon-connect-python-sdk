from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociateFraudsterRequest(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain that contains the fraudster."""

    watchlist_id: str = Field(alias="WatchlistId")
    """The identifier of the watchlist that you want to disassociate from the fraudster."""

    fraudster_id: str = Field(alias="FraudsterId")
    """The identifier of the fraudster to be disassociated from the watchlist."""


class DisassociateFraudsterRequestDict(TypedDict):
    domain_id: str
    watchlist_id: str
    fraudster_id: str
