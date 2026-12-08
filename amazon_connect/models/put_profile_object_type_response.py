from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .object_type_field import ObjectTypeField, ObjectTypeFieldDict


class PutProfileObjectTypeResponse(SdkBaseModel):
    object_type_name: str = Field(alias="ObjectTypeName")
    """The name of the profile object type."""

    description: str = Field(alias="Description")
    """Description of the profile object type."""

    template_id: Optional[str] = Field(default=UNSET, alias="TemplateId")
    """A unique identifier for the object template."""

    expiration_days: Optional[int] = Field(default=UNSET, alias="ExpirationDays")
    """The number of days until the data in the object expires."""

    encryption_key: Optional[str] = Field(default=UNSET, alias="EncryptionKey")
    """The customer-provided key to encrypt the profile object that will be created in this profile object type."""

    allow_profile_creation: Optional[bool] = Field(default=UNSET, alias="AllowProfileCreation")
    """Indicates whether a profile should be created when data is received if one doesn’t exist for an object of this
    type. The default is FALSE. If the AllowProfileCreation flag is set to FALSE, then the service tries to fetch a
    standard profile and associate this object with the profile. If it is set to TRUE, and if no match is found, then
    the service creates a new standard profile."""

    source_last_updated_timestamp_format: Optional[str] = Field(default=UNSET, alias="SourceLastUpdatedTimestampFormat")
    """The format of your sourceLastUpdatedTimestamp that was previously set up in fields that were parsed using
    SimpleDateFormat. If you have sourceLastUpdatedTimestamp in your field, you must set up
    sourceLastUpdatedTimestampFormat."""

    max_profile_object_count: Optional[int] = Field(default=UNSET, alias="MaxProfileObjectCount")
    """The amount of profile object max count assigned to the object type."""

    max_available_profile_object_count: Optional[int] = Field(default=UNSET, alias="MaxAvailableProfileObjectCount")
    """The amount of provisioned profile object max count available."""

    source_priority: Optional[int] = Field(default=UNSET, alias="SourcePriority")
    """An integer that determines the priority of this object type when data from multiple sources is ingested. Lower
    values take priority. Object types without a specified source priority default to the lowest priority."""

    fields: Optional[dict[str, ObjectTypeField]] = Field(default=UNSET, alias="Fields")
    """A map of the name and ObjectType field."""

    keys: Optional[dict[str, Any]] = Field(default=UNSET, alias="Keys")
    """A list of unique keys that can be used to map data to the profile."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp of when the domain was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedAt")
    """The timestamp of when the domain was most recently edited."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class PutProfileObjectTypeResponseDict(TypedDict):
    object_type_name: str
    description: str
    template_id: NotRequired[str]
    expiration_days: NotRequired[int]
    encryption_key: NotRequired[str]
    allow_profile_creation: NotRequired[bool]
    source_last_updated_timestamp_format: NotRequired[str]
    max_profile_object_count: NotRequired[int]
    max_available_profile_object_count: NotRequired[int]
    source_priority: NotRequired[int]
    fields: NotRequired[dict[str, ObjectTypeFieldDict]]
    keys: NotRequired[dict[str, Any]]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
