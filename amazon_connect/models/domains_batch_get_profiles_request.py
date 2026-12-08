from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DomainsBatchGetProfilesRequest(SdkBaseModel):
    profile_ids: list[str] = Field(alias="ProfileIds")
    """List of unique identifiers for customer profiles to retrieve."""


class DomainsBatchGetProfilesRequestDict(TypedDict):
    profile_ids: list[str]
