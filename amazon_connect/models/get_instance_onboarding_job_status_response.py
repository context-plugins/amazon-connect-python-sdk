from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_onboarding_job_status import InstanceOnboardingJobStatus, InstanceOnboardingJobStatusDict


class GetInstanceOnboardingJobStatusResponse(SdkBaseModel):
    connect_instance_onboarding_job_status: Optional[InstanceOnboardingJobStatus] = Field(
        default=UNSET, alias="connectInstanceOnboardingJobStatus"
    )


class GetInstanceOnboardingJobStatusResponseDict(TypedDict):
    connect_instance_onboarding_job_status: NotRequired[InstanceOnboardingJobStatusDict]
