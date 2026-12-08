from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnalyticsDataSetsResult(SdkBaseModel):
    data_set_id: Optional[str] = Field(default=UNSET, alias="DataSetId")
    """The identifier of the dataset."""

    data_set_name: Optional[str] = Field(default=UNSET, alias="DataSetName")
    """The name of the dataset."""


class AnalyticsDataSetsResultDict(TypedDict):
    data_set_id: NotRequired[str]
    data_set_name: NotRequired[str]
