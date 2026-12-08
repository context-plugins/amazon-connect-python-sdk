from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_storage_config import InstanceStorageConfig, InstanceStorageConfigDict


class InstanceStorageConfigRequestUpdateInstanceStorageConfig(SdkBaseModel):
    storage_config: InstanceStorageConfig = Field(alias="StorageConfig")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class InstanceStorageConfigRequestUpdateInstanceStorageConfigDict(TypedDict):
    storage_config: InstanceStorageConfigDict
    client_token: NotRequired[str]
