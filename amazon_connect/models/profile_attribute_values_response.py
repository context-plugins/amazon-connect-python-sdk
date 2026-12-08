from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value_item import AttributeValueItem, AttributeValueItemDict


class ProfileAttributeValuesResponse(SdkBaseModel):
    domain_name: Optional[str] = Field(default=UNSET, alias="DomainName")
    """The name of the domain."""

    attribute_name: Optional[str] = Field(default=UNSET, alias="AttributeName")
    """The attribute name."""

    items: Optional[list[AttributeValueItem]] = Field(default=UNSET, alias="Items")
    """The items returned as part of the response."""

    status_code: Optional[int] = Field(default=UNSET, alias="StatusCode")
    """The status code for the response."""


class ProfileAttributeValuesResponseDict(TypedDict):
    domain_name: NotRequired[str]
    attribute_name: NotRequired[str]
    items: NotRequired[list[AttributeValueItemDict]]
    status_code: NotRequired[int]
