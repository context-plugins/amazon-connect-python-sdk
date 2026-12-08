from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.attachment_scope_update_attached_files_configuration_response import (
    AttachmentScopeUpdateAttachedFilesConfigurationResponseOrStr,
)
from .extension_configuration import ExtensionConfiguration, ExtensionConfigurationDict


class UpdateAttachedFilesConfigurationResponse(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance."""

    attachment_scope: AttachmentScopeUpdateAttachedFilesConfigurationResponseOrStr = Field(alias="AttachmentScope")
    """The scope of the attachment."""

    maximum_size_limit_in_bytes: Optional[int] = Field(default=UNSET, alias="MaximumSizeLimitInBytes")
    """The maximum size limit for attached files in bytes."""

    extension_configuration: Optional[ExtensionConfiguration] = Field(default=UNSET, alias="ExtensionConfiguration")
    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when the configuration was last modified."""


class UpdateAttachedFilesConfigurationResponseDict(TypedDict):
    instance_id: str
    attachment_scope: AttachmentScopeUpdateAttachedFilesConfigurationResponseOrStr
    maximum_size_limit_in_bytes: NotRequired[int]
    extension_configuration: NotRequired[ExtensionConfigurationDict]
    last_modified_time: NotRequired[RFC3339DateTime]
