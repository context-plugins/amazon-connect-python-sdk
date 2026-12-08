from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_storage_config import InstanceStorageConfig, InstanceStorageConfigDict


class ListInstanceStorageConfigsResponse(SdkBaseModel):
    storage_configs: Optional[list[InstanceStorageConfig]] = Field(default=UNSET, alias="StorageConfigs")
    """A valid storage type."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListInstanceStorageConfigsResponseDict(TypedDict):
    storage_configs: NotRequired[list[InstanceStorageConfigDict]]
    next_token: NotRequired[str]
