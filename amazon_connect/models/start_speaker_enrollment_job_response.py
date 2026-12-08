from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .speaker_enrollment_job import SpeakerEnrollmentJob, SpeakerEnrollmentJobDict


class StartSpeakerEnrollmentJobResponse(SdkBaseModel):
    job: Optional[SpeakerEnrollmentJob] = Field(default=UNSET, alias="Job")


class StartSpeakerEnrollmentJobResponseDict(TypedDict):
    job: NotRequired[SpeakerEnrollmentJobDict]
