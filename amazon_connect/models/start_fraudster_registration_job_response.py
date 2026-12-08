from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fraudster_registration_job import FraudsterRegistrationJob, FraudsterRegistrationJobDict


class StartFraudsterRegistrationJobResponse(SdkBaseModel):
    job: Optional[FraudsterRegistrationJob] = Field(default=UNSET, alias="Job")


class StartFraudsterRegistrationJobResponseDict(TypedDict):
    job: NotRequired[FraudsterRegistrationJobDict]
