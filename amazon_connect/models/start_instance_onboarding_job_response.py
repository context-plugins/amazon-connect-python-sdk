from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_onboarding_job_status import InstanceOnboardingJobStatus, InstanceOnboardingJobStatusDict


class StartInstanceOnboardingJobResponse(SdkBaseModel):
    connect_instance_onboarding_job_status: Optional[InstanceOnboardingJobStatus] = Field(
        default=UNSET, alias="connectInstanceOnboardingJobStatus"
    )


class StartInstanceOnboardingJobResponseDict(TypedDict):
    connect_instance_onboarding_job_status: NotRequired[InstanceOnboardingJobStatusDict]
