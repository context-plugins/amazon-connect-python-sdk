from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CatalogItem(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier for the catalog item."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The display name of the catalog item."""

    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The product code or SKU of the catalog item."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type classification of the catalog item."""

    category: Optional[str] = Field(default=UNSET, alias="Category")
    """The category to which the catalog item belongs."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A detailed description of the catalog item."""

    additional_information: Optional[str] = Field(default=UNSET, alias="AdditionalInformation")
    """Supplementary information about the catalog item beyond the basic description."""

    image_link: Optional[str] = Field(default=UNSET, alias="ImageLink")
    """The URL link to the item's image."""

    link: Optional[str] = Field(default=UNSET, alias="Link")
    """The URL link to the item's detailed page or external resource."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The timestamp when the catalog item was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The timestamp when the catalog item was last updated."""

    price: Optional[str] = Field(default=UNSET, alias="Price")
    """The price of the catalog item."""

    attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="Attributes")
    """Additional attributes or properties associated with the catalog item stored as key-value pairs."""


class CatalogItemDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    code: NotRequired[str]
    type_: NotRequired[str]
    category: NotRequired[str]
    description: NotRequired[str]
    additional_information: NotRequired[str]
    image_link: NotRequired[str]
    link: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    price: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
