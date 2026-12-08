from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attached_files_configuration import AttachedFilesConfiguration, AttachedFilesConfigurationDict


class DescribeAttachedFilesConfigurationResponse(SdkBaseModel):
    attached_files_configuration: AttachedFilesConfiguration = Field(alias="AttachedFilesConfiguration")


class DescribeAttachedFilesConfigurationResponseDict(TypedDict):
    attached_files_configuration: AttachedFilesConfigurationDict
