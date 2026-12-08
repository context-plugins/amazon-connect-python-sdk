from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListApprovedOriginsResponse(SdkBaseModel):
    origins: Optional[list[str]] = Field(default=UNSET, alias="Origins")
    """The approved origins."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListApprovedOriginsResponseDict(TypedDict):
    origins: NotRequired[list[str]]
    next_token: NotRequired[str]
