from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_key import SecurityKey, SecurityKeyDict


class ListSecurityKeysResponse(SdkBaseModel):
    security_keys: Optional[list[SecurityKey]] = Field(default=UNSET, alias="SecurityKeys")
    """The security keys."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListSecurityKeysResponseDict(TypedDict):
    security_keys: NotRequired[list[SecurityKeyDict]]
    next_token: NotRequired[str]
