from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.content_type_amazon_connect_service_object_types_api import (
    ContentTypeAmazonConnectServiceObjectTypesApiOrStr,
)


class ObjectTypeField(SdkBaseModel):
    source: Optional[str] = Field(default=UNSET, alias="Source")
    """A field of a ProfileObject. For example: _source.FirstName, where “_source” is a ProfileObjectType of a Zendesk
    user and “FirstName” is a field in that ObjectType."""

    target: Optional[str] = Field(default=UNSET, alias="Target")
    """The location of the data in the standard ProfileObject model. For example: _profile.Address.PostalCode. Do not
    include sensitive or personally identifiable information (PII) in the target field name."""

    content_type: Optional[ContentTypeAmazonConnectServiceObjectTypesApiOrStr] = Field(
        default=UNSET, alias="ContentType"
    )
    """The content type of the field. Used for determining equality when searching."""


class ObjectTypeFieldDict(TypedDict):
    source: NotRequired[str]
    target: NotRequired[str]
    content_type: NotRequired[ContentTypeAmazonConnectServiceObjectTypesApiOrStr]
