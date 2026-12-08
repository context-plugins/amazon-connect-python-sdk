from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .text_attributes import TextAttributes, TextAttributesDict


class FieldAttributes(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[TextAttributes] = UNSET


class FieldAttributesDict(TypedDict):
    text: NotRequired[TextAttributesDict]
