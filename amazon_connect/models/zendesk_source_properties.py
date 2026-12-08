from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ZendeskSourceProperties(SdkBaseModel):
    object_: str = Field(alias="Object")
    """The object specified in the Zendesk flow source."""


class ZendeskSourcePropertiesDict(TypedDict):
    object_: str
