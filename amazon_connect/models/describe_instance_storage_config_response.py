from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_storage_config import InstanceStorageConfig, InstanceStorageConfigDict


class DescribeInstanceStorageConfigResponse(SdkBaseModel):
    storage_config: Optional[InstanceStorageConfig] = Field(default=UNSET, alias="StorageConfig")


class DescribeInstanceStorageConfigResponseDict(TypedDict):
    storage_config: NotRequired[InstanceStorageConfigDict]
