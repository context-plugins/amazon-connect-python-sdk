from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison_operator import ComparisonOperatorOrStr


class ObjectAttribute(SdkBaseModel):
    source: Optional[str] = Field(default=UNSET, alias="Source")
    """An attribute contained within a source object."""

    field_name: Optional[str] = Field(default=UNSET, alias="FieldName")
    """A field defined within an object type."""

    comparison_operator: ComparisonOperatorOrStr = Field(alias="ComparisonOperator")
    """The operator used to compare an attribute against a list of values."""

    values: list[str] = Field(alias="Values")
    """A list of attribute values used for comparison."""


class ObjectAttributeDict(TypedDict):
    source: NotRequired[str]
    field_name: NotRequired[str]
    comparison_operator: ComparisonOperatorOrStr
    values: list[str]
