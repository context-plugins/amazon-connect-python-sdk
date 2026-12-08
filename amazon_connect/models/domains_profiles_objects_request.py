from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .object_filter import ObjectFilter, ObjectFilterDict


class DomainsProfilesObjectsRequest(SdkBaseModel):
    object_type_name: str = Field(alias="ObjectTypeName")
    """The name of the profile object type."""

    profile_id: str = Field(alias="ProfileId")
    """The unique identifier of a customer profile."""

    object_filter: Optional[ObjectFilter] = Field(default=UNSET, alias="ObjectFilter")


class DomainsProfilesObjectsRequestDict(TypedDict):
    object_type_name: str
    profile_id: str
    object_filter: NotRequired[ObjectFilterDict]
