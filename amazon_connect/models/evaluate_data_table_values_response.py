from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_table_evaluated_value import DataTableEvaluatedValue, DataTableEvaluatedValueDict


class EvaluateDataTableValuesResponse(SdkBaseModel):
    values: list[DataTableEvaluatedValue] = Field(alias="Values")
    """A list of evaluated values with their computed results, error information, and metadata."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""


class EvaluateDataTableValuesResponseDict(TypedDict):
    values: list[DataTableEvaluatedValueDict]
    next_token: NotRequired[str]
