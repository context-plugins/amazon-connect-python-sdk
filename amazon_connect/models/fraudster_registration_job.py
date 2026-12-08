from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .failure_details import FailureDetails, FailureDetailsDict
from .input_data_config import InputDataConfig, InputDataConfigDict
from .job_progress import JobProgress, JobProgressDict
from .output_data_config import OutputDataConfig, OutputDataConfigDict
from .registration_config import RegistrationConfig, RegistrationConfigDict


class FraudsterRegistrationJob(SdkBaseModel):
    job_name: Optional[str] = Field(default=UNSET, alias="JobName")
    """The client-provided name for the fraudster registration job."""

    job_id: Optional[str] = Field(default=UNSET, alias="JobId")
    """The service-generated identifier for the fraudster registration job."""

    job_status: Optional[str] = Field(default=UNSET, alias="JobStatus")
    """The current status of the fraudster registration job."""

    domain_id: Optional[str] = Field(default=UNSET, alias="DomainId")
    """The identifier of the domain that contains the fraudster registration job."""

    data_access_role_arn: Optional[str] = Field(default=UNSET, alias="DataAccessRoleArn")
    """The IAM role Amazon Resource Name (ARN) that grants Voice ID permissions to access customer's buckets to read the
    input manifest file and write the job output file."""

    registration_config: Optional[RegistrationConfig] = Field(default=UNSET, alias="RegistrationConfig")
    input_data_config: Optional[InputDataConfig] = Field(default=UNSET, alias="InputDataConfig")
    output_data_config: Optional[OutputDataConfig] = Field(default=UNSET, alias="OutputDataConfig")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """A timestamp of when the fraudster registration job was created."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndedAt")
    """A timestamp of when the fraudster registration job ended."""

    failure_details: Optional[FailureDetails] = Field(default=UNSET, alias="FailureDetails")
    job_progress: Optional[JobProgress] = Field(default=UNSET, alias="JobProgress")


class FraudsterRegistrationJobDict(TypedDict):
    job_name: NotRequired[str]
    job_id: NotRequired[str]
    job_status: NotRequired[str]
    domain_id: NotRequired[str]
    data_access_role_arn: NotRequired[str]
    registration_config: NotRequired[RegistrationConfigDict]
    input_data_config: NotRequired[InputDataConfigDict]
    output_data_config: NotRequired[OutputDataConfigDict]
    created_at: NotRequired[RFC3339DateTime]
    ended_at: NotRequired[RFC3339DateTime]
    failure_details: NotRequired[FailureDetailsDict]
    job_progress: NotRequired[JobProgressDict]
