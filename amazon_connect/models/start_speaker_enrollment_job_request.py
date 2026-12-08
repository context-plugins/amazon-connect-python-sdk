from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enrollment_config import EnrollmentConfig, EnrollmentConfigDict
from .input_data_config import InputDataConfig, InputDataConfigDict
from .output_data_config import OutputDataConfig, OutputDataConfigDict


class StartSpeakerEnrollmentJobRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    job_name: Optional[str] = Field(default=UNSET, alias="JobName")
    """A name for your speaker enrollment job."""

    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain that contains the speaker enrollment job and in which the speakers are enrolled."""

    data_access_role_arn: str = Field(alias="DataAccessRoleArn")
    """The IAM role Amazon Resource Name (ARN) that grants Voice ID permissions to access customer's buckets to read the
    input manifest file and write the job output file. Refer to Batch enrollment using audio data from prior calls for
    the permissions needed in this role."""

    enrollment_config: Optional[EnrollmentConfig] = Field(default=UNSET, alias="EnrollmentConfig")
    input_data_config: InputDataConfig = Field(alias="InputDataConfig")
    output_data_config: OutputDataConfig = Field(alias="OutputDataConfig")


class StartSpeakerEnrollmentJobRequestDict(TypedDict):
    client_token: NotRequired[str]
    job_name: NotRequired[str]
    domain_id: str
    data_access_role_arn: str
    enrollment_config: NotRequired[EnrollmentConfigDict]
    input_data_config: InputDataConfigDict
    output_data_config: OutputDataConfigDict
