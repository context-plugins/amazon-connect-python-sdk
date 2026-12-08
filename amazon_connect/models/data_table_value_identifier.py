from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .primary_value import PrimaryValue, PrimaryValueDict


class DataTableValueIdentifier(SdkBaseModel):
    primary_values: Optional[list[PrimaryValue]] = Field(default=UNSET, alias="PrimaryValues")
    """The identifier's primary values."""

    attribute_name: str = Field(alias="AttributeName")
    """The identifier's attribute name."""


class DataTableValueIdentifierDict(TypedDict):
    primary_values: NotRequired[list[PrimaryValueDict]]
    attribute_name: str
