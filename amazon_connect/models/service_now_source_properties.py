from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceNowSourceProperties(SdkBaseModel):
    object_: str = Field(alias="Object")
    """The object specified in the ServiceNow flow source."""


class ServiceNowSourcePropertiesDict(TypedDict):
    object_: str
