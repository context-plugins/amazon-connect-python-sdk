from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source_connector_type import SourceConnectorTypeOrStr


class AppflowIntegrationWorkflowAttributes(SdkBaseModel):
    source_connector_type: SourceConnectorTypeOrStr = Field(alias="SourceConnectorType")
    """Specifies the source connector type, such as Salesforce, ServiceNow, and Marketo. Indicates source of
    ingestion."""

    connector_profile_name: str = Field(alias="ConnectorProfileName")
    """The name of the AppFlow connector profile used for ingestion."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role. Customer Profiles assumes this role to create resources on your
    behalf as part of workflow execution."""


class AppflowIntegrationWorkflowAttributesDict(TypedDict):
    source_connector_type: SourceConnectorTypeOrStr
    connector_profile_name: str
    role_arn: NotRequired[str]
