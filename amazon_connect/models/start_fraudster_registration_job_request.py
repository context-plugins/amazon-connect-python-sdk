from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .input_data_config import InputDataConfig, InputDataConfigDict
from .output_data_config import OutputDataConfig, OutputDataConfigDict
from .registration_config import RegistrationConfig, RegistrationConfigDict


class StartFraudsterRegistrationJobRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    job_name: Optional[str] = Field(default=UNSET, alias="JobName")
    """The name of the new fraudster registration job."""

    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain that contains the fraudster registration job and in which the fraudsters are
    registered."""

    data_access_role_arn: str = Field(alias="DataAccessRoleArn")
    """The IAM role Amazon Resource Name (ARN) that grants Voice ID permissions to access customer's buckets to read the
    input manifest file and write the Job output file. Refer to the Create and edit a fraudster watchlist documentation
    for the permissions needed in this role."""

    registration_config: Optional[RegistrationConfig] = Field(default=UNSET, alias="RegistrationConfig")
    input_data_config: InputDataConfig = Field(alias="InputDataConfig")
    output_data_config: OutputDataConfig = Field(alias="OutputDataConfig")


class StartFraudsterRegistrationJobRequestDict(TypedDict):
    client_token: NotRequired[str]
    job_name: NotRequired[str]
    domain_id: str
    data_access_role_arn: str
    registration_config: NotRequired[RegistrationConfigDict]
    input_data_config: InputDataConfigDict
    output_data_config: OutputDataConfigDict
