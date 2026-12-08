from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .primary_value import PrimaryValue, PrimaryValueDict


class DataTableValueEvaluationSet(SdkBaseModel):
    primary_values: Optional[list[PrimaryValue]] = Field(default=UNSET, alias="PrimaryValues")
    """The set's primary values."""

    attribute_names: list[str] = Field(alias="AttributeNames")
    """The set's attribute names."""


class DataTableValueEvaluationSetDict(TypedDict):
    primary_values: NotRequired[list[PrimaryValueDict]]
    attribute_names: list[str]
