from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DomainsProfilesObjectsRequestPutProfileObject(SdkBaseModel):
    object_type_name: str = Field(alias="ObjectTypeName")
    """The name of the profile object type."""

    object_: str = Field(alias="Object")
    """A string that is serialized from a JSON object."""


class DomainsProfilesObjectsRequestPutProfileObjectDict(TypedDict):
    object_type_name: str
    object_: str
