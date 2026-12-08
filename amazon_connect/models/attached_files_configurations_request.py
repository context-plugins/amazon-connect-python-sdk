from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .extension_configuration import ExtensionConfiguration, ExtensionConfigurationDict


class AttachedFilesConfigurationsRequest(SdkBaseModel):
    maximum_size_limit_in_bytes: Optional[int] = Field(default=UNSET, alias="MaximumSizeLimitInBytes")
    """The maximum size limit for attached files in bytes. The minimum value is 1 and the maximum value is 104857600
    (100 MB)."""

    extension_configuration: Optional[ExtensionConfiguration] = Field(default=UNSET, alias="ExtensionConfiguration")


class AttachedFilesConfigurationsRequestDict(TypedDict):
    maximum_size_limit_in_bytes: NotRequired[int]
    extension_configuration: NotRequired[ExtensionConfigurationDict]
