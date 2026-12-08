from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OperandTwo(SdkBaseModel):
    """Exactly one member is set."""

    string_value: Optional[str] = Field(default=UNSET, alias="stringValue")
    """String value type."""

    boolean_value: Optional[bool] = Field(default=UNSET, alias="booleanValue")
    """Boolean value type."""

    double_value: Optional[float] = Field(default=UNSET, alias="doubleValue")
    """Double value type."""

    empty_value: Optional[dict[str, Any]] = Field(default=UNSET, alias="emptyValue")


class OperandTwoDict(TypedDict):
    string_value: NotRequired[str]
    boolean_value: NotRequired[bool]
    double_value: NotRequired[float]
    empty_value: NotRequired[dict[str, Any]]
