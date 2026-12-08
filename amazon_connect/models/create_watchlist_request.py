from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateWatchlistRequest(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain that contains the watchlist."""

    name: str = Field(alias="Name")
    """The name of the watchlist."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A brief description of this watchlist."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class CreateWatchlistRequestDict(TypedDict):
    domain_id: str
    name: str
    description: NotRequired[str]
    client_token: NotRequired[str]
