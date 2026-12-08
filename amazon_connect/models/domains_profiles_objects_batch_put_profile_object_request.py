from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_put_profile_object_request_item import (
    BatchPutProfileObjectRequestItem,
    BatchPutProfileObjectRequestItemDict,
)


class DomainsProfilesObjectsBatchPutProfileObjectRequest(SdkBaseModel):
    object_type_name: str = Field(alias="ObjectTypeName")
    """The name of the profile object type."""

    items: list[BatchPutProfileObjectRequestItem] = Field(alias="Items")
    """A list of items to add to the domain."""


class DomainsProfilesObjectsBatchPutProfileObjectRequestDict(TypedDict):
    object_type_name: str
    items: list[BatchPutProfileObjectRequestItemDict]
