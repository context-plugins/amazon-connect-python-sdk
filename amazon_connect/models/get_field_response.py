from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .field_attributes import FieldAttributes, FieldAttributesDict


class GetFieldResponse(SdkBaseModel):
    field_id: str = Field(alias="fieldId")
    """Unique identifier of the field."""

    name: str
    """Name of the field."""

    field_arn: str = Field(alias="fieldArn")
    """The Amazon Resource Name (ARN) of the field."""

    description: Optional[str] = UNSET
    """Description of the field."""

    type_: str = Field(alias="type")
    """Type of the field."""

    namespace: str
    """Namespace of the field."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that represent tags on a resource. Tags are used to organize, track, or control access
    for this resource."""

    deleted: Optional[bool] = UNSET
    """Denotes whether or not the resource has been deleted."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdTime")
    """Timestamp at which the resource was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")
    """Timestamp at which the resource was created or last modified."""

    attributes: Optional[FieldAttributes] = UNSET
    """Exactly one member is set."""


class GetFieldResponseDict(TypedDict):
    field_id: str
    name: str
    field_arn: str
    description: NotRequired[str]
    type_: str
    namespace: str
    tags: NotRequired[dict[str, str]]
    deleted: NotRequired[bool]
    created_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
    attributes: NotRequired[FieldAttributesDict]
