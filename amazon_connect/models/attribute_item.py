from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AttributeItem(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of an attribute defined in a profile object type."""


class AttributeItemDict(TypedDict):
    name: str
