from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.integration_type_instance_integration_associations_request import (
    IntegrationTypeInstanceIntegrationAssociationsRequestOrStr,
)
from .enums.source_type_instance_integration_associations_request import (
    SourceTypeInstanceIntegrationAssociationsRequestOrStr,
)


class InstanceIntegrationAssociationsRequest(SdkBaseModel):
    integration_type: IntegrationTypeInstanceIntegrationAssociationsRequestOrStr = Field(alias="IntegrationType")
    """The type of information to be ingested."""

    integration_arn: str = Field(alias="IntegrationArn")
    """The Amazon Resource Name (ARN) of the integration. When integrating with Amazon Web Services End User Messaging,
    the Connect Customer and Amazon Web Services End User Messaging instances must be in the same account."""

    source_application_url: Optional[str] = Field(default=UNSET, alias="SourceApplicationUrl")
    """The URL for the external application. This field is only required for the EVENT integration type."""

    source_application_name: Optional[str] = Field(default=UNSET, alias="SourceApplicationName")
    """The name of the external application. This field is only required for the EVENT integration type."""

    source_type: Optional[SourceTypeInstanceIntegrationAssociationsRequestOrStr] = Field(
        default=UNSET, alias="SourceType"
    )
    """The type of the data source. This field is only required for the EVENT integration type."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class InstanceIntegrationAssociationsRequestDict(TypedDict):
    integration_type: IntegrationTypeInstanceIntegrationAssociationsRequestOrStr
    integration_arn: str
    source_application_url: NotRequired[str]
    source_application_name: NotRequired[str]
    source_type: NotRequired[SourceTypeInstanceIntegrationAssociationsRequestOrStr]
    tags: NotRequired[dict[str, str]]
