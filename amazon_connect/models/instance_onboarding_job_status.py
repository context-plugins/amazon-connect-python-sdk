from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceOnboardingJobStatus(SdkBaseModel):
    connect_instance_id: str = Field(alias="connectInstanceId")
    status: str
    failure_code: Optional[str] = Field(default=UNSET, alias="failureCode")


class InstanceOnboardingJobStatusDict(TypedDict):
    connect_instance_id: str
    status: str
    failure_code: NotRequired[str]
