from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldValueUnion(SdkBaseModel):
    boolean_value: Optional[bool] = Field(default=UNSET, alias="BooleanValue")
    """A Boolean number value type."""

    double_value: Optional[float] = Field(default=UNSET, alias="DoubleValue")
    """A Double number value type."""

    empty_value: Optional[dict[str, Any]] = Field(default=UNSET, alias="EmptyValue")
    string_value: Optional[str] = Field(default=UNSET, alias="StringValue")
    """String value type."""


class FieldValueUnionDict(TypedDict):
    boolean_value: NotRequired[bool]
    double_value: NotRequired[float]
    empty_value: NotRequired[dict[str, Any]]
    string_value: NotRequired[str]
