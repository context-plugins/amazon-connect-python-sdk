from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MarketoSourceProperties(SdkBaseModel):
    object_: str = Field(alias="Object")
    """The object specified in the Marketo flow source."""


class MarketoSourcePropertiesDict(TypedDict):
    object_: str
