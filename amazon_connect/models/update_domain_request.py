from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .server_side_encryption_configuration import (
    ServerSideEncryptionConfiguration,
    ServerSideEncryptionConfigurationDict,
)


class UpdateDomainRequest(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain to be updated."""

    name: str = Field(alias="Name")
    """The name of the domain."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A brief description about this domain."""

    server_side_encryption_configuration: ServerSideEncryptionConfiguration = Field(
        alias="ServerSideEncryptionConfiguration"
    )


class UpdateDomainRequestDict(TypedDict):
    domain_id: str
    name: str
    description: NotRequired[str]
    server_side_encryption_configuration: ServerSideEncryptionConfigurationDict
