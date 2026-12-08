from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .application_config import ApplicationConfig, ApplicationConfigDict
from .application_source_config import ApplicationSourceConfig, ApplicationSourceConfigDict
from .auth_config import AuthConfig, AuthConfigDict
from .enums.application_type import ApplicationTypeOrStr
from .iframe_config import IframeConfig, IframeConfigDict
from .publication import Publication, PublicationDict
from .subscription import Subscription, SubscriptionDict


class GetApplicationResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the Application."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """A unique identifier for the Application."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the application."""

    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The namespace of the application."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the application."""

    application_source_config: Optional[ApplicationSourceConfig] = Field(default=UNSET, alias="ApplicationSourceConfig")
    subscriptions: Optional[list[Subscription]] = Field(default=UNSET, alias="Subscriptions")
    """The events that the application subscribes."""

    publications: Optional[list[Publication]] = Field(default=UNSET, alias="Publications")
    """The events that the application publishes."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """The created time of the Application."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The last modified time of the Application."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where the application was last modified."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1",
    "key2":"value2"} }."""

    permissions: Optional[list[str]] = Field(default=UNSET, alias="Permissions")
    """The configuration of events or requests that the application has access to."""

    is_service: Optional[bool] = Field(default=UNSET, alias="IsService")
    """Indicates whether the application is a service."""

    initialization_timeout: Optional[int] = Field(default=UNSET, alias="InitializationTimeout")
    """The maximum time in milliseconds allowed to establish a connection with the workspace."""

    application_config: Optional[ApplicationConfig] = Field(default=UNSET, alias="ApplicationConfig")
    iframe_config: Optional[IframeConfig] = Field(default=UNSET, alias="IframeConfig")
    application_type: Optional[ApplicationTypeOrStr] = Field(default=UNSET, alias="ApplicationType")
    """The type of application."""

    auth_config: Optional[AuthConfig] = Field(default=UNSET, alias="AuthConfig")


class GetApplicationResponseDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    namespace: NotRequired[str]
    description: NotRequired[str]
    application_source_config: NotRequired[ApplicationSourceConfigDict]
    subscriptions: NotRequired[list[SubscriptionDict]]
    publications: NotRequired[list[PublicationDict]]
    created_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    permissions: NotRequired[list[str]]
    is_service: NotRequired[bool]
    initialization_timeout: NotRequired[int]
    application_config: NotRequired[ApplicationConfigDict]
    iframe_config: NotRequired[IframeConfigDict]
    application_type: NotRequired[ApplicationTypeOrStr]
    auth_config: NotRequired[AuthConfigDict]
