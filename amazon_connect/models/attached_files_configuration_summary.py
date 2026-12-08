from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attachment_scope import AttachmentScopeOrStr
from .extension_configuration import ExtensionConfiguration, ExtensionConfigurationDict


class AttachedFilesConfigurationSummary(SdkBaseModel):
    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance."""

    attachment_scope: AttachmentScopeOrStr = Field(alias="AttachmentScope")
    """The scope of the attachment. Valid values are EMAIL, CHAT, CASE, and TASK."""

    maximum_size_limit_in_bytes: Optional[int] = Field(default=UNSET, alias="MaximumSizeLimitInBytes")
    extension_configuration: Optional[ExtensionConfiguration] = Field(default=UNSET, alias="ExtensionConfiguration")


class AttachedFilesConfigurationSummaryDict(TypedDict):
    instance_id: str
    attachment_scope: AttachmentScopeOrStr
    maximum_size_limit_in_bytes: NotRequired[int]
    extension_configuration: NotRequired[ExtensionConfigurationDict]
