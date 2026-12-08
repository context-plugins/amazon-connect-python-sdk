from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .object_type_field import ObjectTypeField, ObjectTypeFieldDict


class GetProfileObjectTypeTemplateResponse(SdkBaseModel):
    template_id: Optional[str] = Field(default=UNSET, alias="TemplateId")
    """A unique identifier for the object template."""

    source_name: Optional[str] = Field(default=UNSET, alias="SourceName")
    """The name of the source of the object template."""

    source_object: Optional[str] = Field(default=UNSET, alias="SourceObject")
    """The source of the object template."""

    default_max_profile_object_count: Optional[int] = Field(default=UNSET, alias="DefaultMaxProfileObjectCount")
    """The default maximum number of objects of this object type that can be stored per profile. This default applies
    when you don't set MaxProfileObjectCount on an object type created from this template. If this value isn't present,
    no default limit applies."""

    default_max_profile_object_count_effective_after: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="DefaultMaxProfileObjectCountEffectiveAfter"
    )
    """The timestamp after which DefaultMaxProfileObjectCount takes effect. The default limit applies only to domains
    created after this time."""

    store_only: Optional[bool] = Field(default=UNSET, alias="StoreOnly")
    """Indicates whether the template is store-only. Objects of an object type created from a store-only template are
    ingested and stored, but the object type can't be used by calculated attributes or event triggers."""

    allow_profile_creation: Optional[bool] = Field(default=UNSET, alias="AllowProfileCreation")
    """Indicates whether a profile should be created when data is received if one doesn’t exist for an object of this
    type. The default is FALSE. If the AllowProfileCreation flag is set to FALSE, then the service tries to fetch a
    standard profile and associate this object with the profile. If it is set to TRUE, and if no match is found, then
    the service creates a new standard profile."""

    source_last_updated_timestamp_format: Optional[str] = Field(default=UNSET, alias="SourceLastUpdatedTimestampFormat")
    """The format of your sourceLastUpdatedTimestamp that was previously set up."""

    fields: Optional[dict[str, ObjectTypeField]] = Field(default=UNSET, alias="Fields")
    """A map of the name and ObjectType field."""

    keys: Optional[dict[str, Any]] = Field(default=UNSET, alias="Keys")
    """A list of unique keys that can be used to map data to the profile."""


class GetProfileObjectTypeTemplateResponseDict(TypedDict):
    template_id: NotRequired[str]
    source_name: NotRequired[str]
    source_object: NotRequired[str]
    default_max_profile_object_count: NotRequired[int]
    default_max_profile_object_count_effective_after: NotRequired[RFC3339DateTime]
    store_only: NotRequired[bool]
    allow_profile_creation: NotRequired[bool]
    source_last_updated_timestamp_format: NotRequired[str]
    fields: NotRequired[dict[str, ObjectTypeFieldDict]]
    keys: NotRequired[dict[str, Any]]
