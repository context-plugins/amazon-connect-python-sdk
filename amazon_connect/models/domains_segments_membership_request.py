from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DomainsSegmentsMembershipRequest(SdkBaseModel):
    profile_ids: list[str] = Field(alias="ProfileIds")
    """The list of profile IDs to query for."""


class DomainsSegmentsMembershipRequestDict(TypedDict):
    profile_ids: list[str]
