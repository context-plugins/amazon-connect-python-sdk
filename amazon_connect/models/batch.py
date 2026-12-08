from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class Batch(SdkBaseModel):
    start_time: RFC3339DateTime = Field(alias="StartTime")
    """Start time of batch to split ingestion."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """End time of batch to split ingestion."""


class BatchDict(TypedDict):
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
