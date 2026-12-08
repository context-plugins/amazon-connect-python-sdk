from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.integration_type import IntegrationTypeOrStr
from .enums.source_type_amazon_connect_service_integration_associations_api import (
    SourceTypeAmazonConnectServiceIntegrationAssociationsApiOrStr,
)


class IntegrationAssociationSummary(SdkBaseModel):
    integration_association_id: Optional[str] = Field(default=UNSET, alias="IntegrationAssociationId")
    """The identifier for the AppIntegration association."""

    integration_association_arn: Optional[str] = Field(default=UNSET, alias="IntegrationAssociationArn")
    """The Amazon Resource Name (ARN) for the AppIntegration association."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    integration_type: Optional[IntegrationTypeOrStr] = Field(default=UNSET, alias="IntegrationType")
    """The integration type."""

    integration_arn: Optional[str] = Field(default=UNSET, alias="IntegrationArn")
    """The Amazon Resource Name (ARN) for the AppIntegration."""

    source_application_url: Optional[str] = Field(default=UNSET, alias="SourceApplicationUrl")
    """The URL for the external application."""

    source_application_name: Optional[str] = Field(default=UNSET, alias="SourceApplicationName")
    """The user-provided, friendly name for the external application."""

    source_type: Optional[SourceTypeAmazonConnectServiceIntegrationAssociationsApiOrStr] = Field(
        default=UNSET, alias="SourceType"
    )
    """The name of the source."""


class IntegrationAssociationSummaryDict(TypedDict):
    integration_association_id: NotRequired[str]
    integration_association_arn: NotRequired[str]
    instance_id: NotRequired[str]
    integration_type: NotRequired[IntegrationTypeOrStr]
    integration_arn: NotRequired[str]
    source_application_url: NotRequired[str]
    source_application_name: NotRequired[str]
    source_type: NotRequired[SourceTypeAmazonConnectServiceIntegrationAssociationsApiOrStr]
