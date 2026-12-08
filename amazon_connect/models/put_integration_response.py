from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.scope_amazon_connect_service_integrations_api import ScopeAmazonConnectServiceIntegrationsApiOrStr


class PutIntegrationResponse(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The unique name of the domain."""

    uri: str = Field(alias="Uri")
    """The URI of the S3 bucket or any other type of data source."""

    object_type_name: Optional[str] = Field(default=UNSET, alias="ObjectTypeName")
    """The name of the profile object type."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The timestamp of when the domain was created."""

    last_updated_at: RFC3339DateTime = Field(alias="LastUpdatedAt")
    """The timestamp of when the domain was most recently edited."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""

    object_type_names: Optional[dict[str, str]] = Field(default=UNSET, alias="ObjectTypeNames")
    """A map in which each key is an event type from an external application such as Segment or Shopify, and each value
    is an ObjectTypeName (template) used to ingest the event. It supports the following event types: SegmentIdentify,
    ShopifyCreateCustomers, ShopifyUpdateCustomers, ShopifyCreateDraftOrders, ShopifyUpdateDraftOrders,
    ShopifyCreateOrders, and ShopifyUpdatedOrders."""

    workflow_id: Optional[str] = Field(default=UNSET, alias="WorkflowId")
    """Unique identifier for the workflow."""

    is_unstructured: Optional[bool] = Field(default=UNSET, alias="IsUnstructured")
    """Boolean that shows if the Flow that's associated with the Integration is created in Amazon Appflow, or with
    ObjectTypeName equals _unstructured via API/CLI in flowDefinition."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role. The Integration uses this role to make Customer Profiles requests
    on your behalf."""

    event_trigger_names: Optional[list[str]] = Field(default=UNSET, alias="EventTriggerNames")
    """A list of unique names for active event triggers associated with the integration. This list would be empty if no
    Event Trigger is associated with the integration."""

    scope: Optional[ScopeAmazonConnectServiceIntegrationsApiOrStr] = Field(default=UNSET, alias="Scope")
    """Specifies whether the integration applies to profile level data (associated with profiles) or domain level data
    (not associated with any specific profile). The default value is PROFILE."""


class PutIntegrationResponseDict(TypedDict):
    domain_name: str
    uri: str
    object_type_name: NotRequired[str]
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
    tags: NotRequired[dict[str, str]]
    object_type_names: NotRequired[dict[str, str]]
    workflow_id: NotRequired[str]
    is_unstructured: NotRequired[bool]
    role_arn: NotRequired[str]
    event_trigger_names: NotRequired[list[str]]
    scope: NotRequired[ScopeAmazonConnectServiceIntegrationsApiOrStr]
