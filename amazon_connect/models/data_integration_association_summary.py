from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .execution_configuration import ExecutionConfiguration, ExecutionConfigurationDict
from .last_execution_status import LastExecutionStatus, LastExecutionStatusDict


class DataIntegrationAssociationSummary(SdkBaseModel):
    data_integration_association_arn: Optional[str] = Field(default=UNSET, alias="DataIntegrationAssociationArn")
    """The Amazon Resource Name (ARN) of the DataIntegration association."""

    data_integration_arn: Optional[str] = Field(default=UNSET, alias="DataIntegrationArn")
    """The Amazon Resource Name (ARN) of the DataIntegration."""

    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """The identifier for the client that is associated with the DataIntegration association."""

    destination_uri: Optional[str] = Field(default=UNSET, alias="DestinationURI")
    """The URI of the data destination."""

    last_execution_status: Optional[LastExecutionStatus] = Field(default=UNSET, alias="LastExecutionStatus")
    execution_configuration: Optional[ExecutionConfiguration] = Field(default=UNSET, alias="ExecutionConfiguration")


class DataIntegrationAssociationSummaryDict(TypedDict):
    data_integration_association_arn: NotRequired[str]
    data_integration_arn: NotRequired[str]
    client_id: NotRequired[str]
    destination_uri: NotRequired[str]
    last_execution_status: NotRequired[LastExecutionStatusDict]
    execution_configuration: NotRequired[ExecutionConfigurationDict]
