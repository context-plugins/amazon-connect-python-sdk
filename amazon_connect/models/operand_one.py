from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OperandOne(SdkBaseModel):
    """Exactly one member is set."""

    field_id: Optional[str] = Field(default=UNSET, alias="fieldId")
    """The field ID that this operand should take the value of."""


class OperandOneDict(TypedDict):
    field_id: NotRequired[str]
