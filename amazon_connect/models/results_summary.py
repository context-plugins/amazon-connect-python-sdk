from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResultsSummary(SdkBaseModel):
    updated_records: Optional[int] = Field(default=UNSET, alias="UpdatedRecords")
    """The number of records that were updated during the upload job."""

    created_records: Optional[int] = Field(default=UNSET, alias="CreatedRecords")
    """The number of records that were newly created during the upload job."""

    failed_records: Optional[int] = Field(default=UNSET, alias="FailedRecords")
    """The number of records that failed to be processed during the upload job."""


class ResultsSummaryDict(TypedDict):
    updated_records: NotRequired[int]
    created_records: NotRequired[int]
    failed_records: NotRequired[int]
