from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_object_type_field import DomainObjectTypeField, DomainObjectTypeFieldDict


class DomainsDomainObjectTypesRequest(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the domain object type."""

    encryption_key: Optional[str] = Field(default=UNSET, alias="EncryptionKey")
    """The customer provided KMS key used to encrypt this type of domain object."""

    fields: dict[str, DomainObjectTypeField] = Field(alias="Fields")
    """A map of field names to their corresponding domain object type field definitions."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class DomainsDomainObjectTypesRequestDict(TypedDict):
    description: NotRequired[str]
    encryption_key: NotRequired[str]
    fields: dict[str, DomainObjectTypeFieldDict]
    tags: NotRequired[dict[str, str]]
