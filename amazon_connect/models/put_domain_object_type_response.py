from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .domain_object_type_field import DomainObjectTypeField, DomainObjectTypeFieldDict


class PutDomainObjectTypeResponse(SdkBaseModel):
    object_type_name: Optional[str] = Field(default=UNSET, alias="ObjectTypeName")
    """The unique name of the domain object type."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the domain object type."""

    encryption_key: Optional[str] = Field(default=UNSET, alias="EncryptionKey")
    """The customer provided KMS key used to encrypt this type of domain object."""

    fields: Optional[dict[str, DomainObjectTypeField]] = Field(default=UNSET, alias="Fields")
    """A map of field names to their corresponding domain object type field definitions."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp of when the domain object type was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp of when the domain object type was most recently edited."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class PutDomainObjectTypeResponseDict(TypedDict):
    object_type_name: NotRequired[str]
    description: NotRequired[str]
    encryption_key: NotRequired[str]
    fields: NotRequired[dict[str, DomainObjectTypeFieldDict]]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
