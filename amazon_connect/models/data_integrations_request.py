from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .app_integrations_schedule_configuration import (
    AppIntegrationsScheduleConfiguration,
    AppIntegrationsScheduleConfigurationDict,
)
from .file_configuration import FileConfiguration, FileConfigurationDict


class DataIntegrationsRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the DataIntegration."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the DataIntegration."""

    kms_key: str = Field(alias="KmsKey")
    """The KMS key ARN for the DataIntegration."""

    source_uri: Optional[str] = Field(default=UNSET, alias="SourceURI")
    """The URI of the data source."""

    schedule_config: Optional[AppIntegrationsScheduleConfiguration] = Field(default=UNSET, alias="ScheduleConfig")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1",
    "key2":"value2"} }."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    file_configuration: Optional[FileConfiguration] = Field(default=UNSET, alias="FileConfiguration")
    object_configuration: Optional[dict[str, Any]] = Field(default=UNSET, alias="ObjectConfiguration")
    """The configuration for what data should be pulled from the source."""


class DataIntegrationsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    kms_key: str
    source_uri: NotRequired[str]
    schedule_config: NotRequired[AppIntegrationsScheduleConfigurationDict]
    tags: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
    file_configuration: NotRequired[FileConfigurationDict]
    object_configuration: NotRequired[dict[str, Any]]
