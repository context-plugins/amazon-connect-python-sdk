from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttributeValueItem(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """An individual value belonging to the given attribute."""


class AttributeValueItemDict(TypedDict):
    value: NotRequired[str]
