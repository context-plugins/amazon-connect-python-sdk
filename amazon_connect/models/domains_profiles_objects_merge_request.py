from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_source_profile_ids import FieldSourceProfileIds, FieldSourceProfileIdsDict


class DomainsProfilesObjectsMergeRequest(SdkBaseModel):
    main_profile_id: str = Field(alias="MainProfileId")
    """The identifier of the profile to be taken."""

    profile_ids_to_be_merged: list[str] = Field(alias="ProfileIdsToBeMerged")
    """The identifier of the profile to be merged into MainProfileId."""

    field_source_profile_ids: Optional[FieldSourceProfileIds] = Field(default=UNSET, alias="FieldSourceProfileIds")


class DomainsProfilesObjectsMergeRequestDict(TypedDict):
    main_profile_id: str
    profile_ids_to_be_merged: list[str]
    field_source_profile_ids: NotRequired[FieldSourceProfileIdsDict]
