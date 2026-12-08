from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TextAttributes(SdkBaseModel):
    is_multiline: bool = Field(alias="isMultiline")
    """Attribute that defines rendering component and validation."""


class TextAttributesDict(TypedDict):
    is_multiline: bool
