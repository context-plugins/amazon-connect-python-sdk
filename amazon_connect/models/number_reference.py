from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NumberReference(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Identifier of the number reference."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """A valid number."""


class NumberReferenceDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[str]
