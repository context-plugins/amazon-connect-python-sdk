from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .primary_value import PrimaryValue, PrimaryValueDict


class BatchDeleteDataTableValueFailureResult(SdkBaseModel):
    primary_values: list[PrimaryValue] = Field(alias="PrimaryValues")
    """The result's primary values."""

    attribute_name: str = Field(alias="AttributeName")
    """The result's attribute name."""

    message: str = Field(alias="Message")
    """The result's message."""


class BatchDeleteDataTableValueFailureResultDict(TypedDict):
    primary_values: list[PrimaryValueDict]
    attribute_name: str
    message: str
