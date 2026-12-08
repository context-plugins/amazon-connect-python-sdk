from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_table_value_evaluation_set import DataTableValueEvaluationSet, DataTableValueEvaluationSetDict


class DataTablesValuesEvaluateRequest(SdkBaseModel):
    values: list[DataTableValueEvaluationSet] = Field(alias="Values")
    """A list of value evaluation sets specifying which primary values and attributes to evaluate."""

    time_zone: Optional[str] = Field(default=UNSET, alias="TimeZone")
    """Optional IANA timezone identifier to use when resolving time based dynamic values. Defaults to the data table
    time zone if not provided."""


class DataTablesValuesEvaluateRequestDict(TypedDict):
    values: list[DataTableValueEvaluationSetDict]
    time_zone: NotRequired[str]
