from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_merging import AutoMerging, AutoMergingDict
from .exporting_config import ExportingConfig, ExportingConfigDict
from .job_schedule import JobSchedule, JobScheduleDict


class MatchingResponse(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """The flag that enables the matching process of duplicate profiles."""

    job_schedule: Optional[JobSchedule] = Field(default=UNSET, alias="JobSchedule")
    auto_merging: Optional[AutoMerging] = Field(default=UNSET, alias="AutoMerging")
    exporting_config: Optional[ExportingConfig] = Field(default=UNSET, alias="ExportingConfig")


class MatchingResponseDict(TypedDict):
    enabled: NotRequired[bool]
    job_schedule: NotRequired[JobScheduleDict]
    auto_merging: NotRequired[AutoMergingDict]
    exporting_config: NotRequired[ExportingConfigDict]
