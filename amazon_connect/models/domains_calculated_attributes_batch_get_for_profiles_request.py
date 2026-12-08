from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition_overrides import ConditionOverrides, ConditionOverridesDict


class DomainsCalculatedAttributesBatchGetForProfilesRequest(SdkBaseModel):
    profile_ids: list[str] = Field(alias="ProfileIds")
    """List of unique identifiers for customer profiles to retrieve."""

    condition_overrides: Optional[ConditionOverrides] = Field(default=UNSET, alias="ConditionOverrides")


class DomainsCalculatedAttributesBatchGetForProfilesRequestDict(TypedDict):
    profile_ids: list[str]
    condition_overrides: NotRequired[ConditionOverridesDict]
