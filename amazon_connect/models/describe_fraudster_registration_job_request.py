from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeFraudsterRegistrationJobRequest(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain that contains the fraudster registration job."""

    job_id: str = Field(alias="JobId")
    """The identifier of the fraudster registration job you are describing."""


class DescribeFraudsterRegistrationJobRequestDict(TypedDict):
    domain_id: str
    job_id: str
