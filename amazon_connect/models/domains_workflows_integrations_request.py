from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .profile_integration_config import ProfileIntegrationConfig, ProfileIntegrationConfigDict


class DomainsWorkflowsIntegrationsRequest(SdkBaseModel):
    workflow_type: Literal["APPFLOW_INTEGRATION"] = Field(default="APPFLOW_INTEGRATION", alias="WorkflowType")
    """The type of workflow. The only supported value is APPFLOW_INTEGRATION."""

    integration_config: ProfileIntegrationConfig = Field(alias="IntegrationConfig")
    object_type_name: str = Field(alias="ObjectTypeName")
    """The name of the profile object type."""

    role_arn: str = Field(alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role. Customer Profiles assumes this role to create resources on your
    behalf as part of workflow execution."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class DomainsWorkflowsIntegrationsRequestDict(TypedDict):
    workflow_type: Literal["APPFLOW_INTEGRATION"]
    integration_config: ProfileIntegrationConfigDict
    object_type_name: str
    role_arn: str
    tags: NotRequired[dict[str, str]]
