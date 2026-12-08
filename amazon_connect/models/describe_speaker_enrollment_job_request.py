from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeSpeakerEnrollmentJobRequest(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain that contains the speaker enrollment job."""

    job_id: str = Field(alias="JobId")
    """The identifier of the speaker enrollment job you are describing."""


class DescribeSpeakerEnrollmentJobRequestDict(TypedDict):
    domain_id: str
    job_id: str
