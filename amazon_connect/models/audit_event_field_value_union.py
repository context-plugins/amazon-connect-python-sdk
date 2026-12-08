from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuditEventFieldValueUnion(SdkBaseModel):
    """Exactly one member is set."""

    string_value: Optional[str] = Field(default=UNSET, alias="stringValue")
    """Can be either null, or have a String value type. Only one value can be provided."""

    double_value: Optional[float] = Field(default=UNSET, alias="doubleValue")
    """Can be either null, or have a Double value type. Only one value can be provided."""

    boolean_value: Optional[bool] = Field(default=UNSET, alias="booleanValue")
    """Can be either null, or have a Boolean value type. Only one value can be provided."""

    empty_value: Optional[dict[str, Any]] = Field(default=UNSET, alias="emptyValue")
    user_arn_value: Optional[str] = Field(default=UNSET, alias="userArnValue")
    """Can be either null, or have a String value type formatted as an ARN. Only one value can be provided."""


class AuditEventFieldValueUnionDict(TypedDict):
    string_value: NotRequired[str]
    double_value: NotRequired[float]
    boolean_value: NotRequired[bool]
    empty_value: NotRequired[dict[str, Any]]
    user_arn_value: NotRequired[str]
