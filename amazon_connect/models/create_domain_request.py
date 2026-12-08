from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .server_side_encryption_configuration import (
    ServerSideEncryptionConfiguration,
    ServerSideEncryptionConfigurationDict,
)
from .tag_model import TagModel, TagModelDict


class CreateDomainRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the domain."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A brief description of this domain."""

    server_side_encryption_configuration: ServerSideEncryptionConfiguration = Field(
        alias="ServerSideEncryptionConfiguration"
    )
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags you want added to the domain."""


class CreateDomainRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    server_side_encryption_configuration: ServerSideEncryptionConfigurationDict
    client_token: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
