from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scope_amazon_connect_service_integrations_api import ScopeAmazonConnectServiceIntegrationsApiOrStr
from .flow_definition import FlowDefinition, FlowDefinitionDict


class DomainsIntegrationsRequestPutIntegration(SdkBaseModel):
    uri: Optional[str] = Field(default=UNSET, alias="Uri")
    """The URI of the S3 bucket or any other type of data source."""

    object_type_name: Optional[str] = Field(default=UNSET, alias="ObjectTypeName")
    """The name of the profile object type."""

    object_type_names: Optional[dict[str, str]] = Field(default=UNSET, alias="ObjectTypeNames")
    """A map in which each key is an event type from an external application such as Segment or Shopify, and each value
    is an ObjectTypeName (template) used to ingest the event. It supports the following event types: SegmentIdentify,
    ShopifyCreateCustomers, ShopifyUpdateCustomers, ShopifyCreateDraftOrders, ShopifyUpdateDraftOrders,
    ShopifyCreateOrders, and ShopifyUpdatedOrders."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""

    flow_definition: Optional[FlowDefinition] = Field(default=UNSET, alias="FlowDefinition")
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role. The Integration uses this role to make Customer Profiles requests
    on your behalf."""

    event_trigger_names: Optional[list[str]] = Field(default=UNSET, alias="EventTriggerNames")
    """A list of unique names for active event triggers associated with the integration."""

    scope: Optional[ScopeAmazonConnectServiceIntegrationsApiOrStr] = Field(default=UNSET, alias="Scope")
    """Specifies whether the integration applies to profile level data (associated with profiles) or domain level data
    (not associated with any specific profile). The default value is PROFILE."""


class DomainsIntegrationsRequestPutIntegrationDict(TypedDict):
    uri: NotRequired[str]
    object_type_name: NotRequired[str]
    object_type_names: NotRequired[dict[str, str]]
    tags: NotRequired[dict[str, str]]
    flow_definition: NotRequired[FlowDefinitionDict]
    role_arn: NotRequired[str]
    event_trigger_names: NotRequired[list[str]]
    scope: NotRequired[ScopeAmazonConnectServiceIntegrationsApiOrStr]
