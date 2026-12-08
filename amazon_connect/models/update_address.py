from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateAddress(SdkBaseModel):
    address1: Optional[str] = Field(default=UNSET, alias="Address1")
    """The first line of a customer address."""

    address2: Optional[str] = Field(default=UNSET, alias="Address2")
    """The second line of a customer address."""

    address3: Optional[str] = Field(default=UNSET, alias="Address3")
    """The third line of a customer address."""

    address4: Optional[str] = Field(default=UNSET, alias="Address4")
    """The fourth line of a customer address."""

    city: Optional[str] = Field(default=UNSET, alias="City")
    """The city in which a customer lives."""

    county: Optional[str] = Field(default=UNSET, alias="County")
    """The county in which a customer lives."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The state in which a customer lives."""

    province: Optional[str] = Field(default=UNSET, alias="Province")
    """The province in which a customer lives."""

    country: Optional[str] = Field(default=UNSET, alias="Country")
    """The country in which a customer lives."""

    postal_code: Optional[str] = Field(default=UNSET, alias="PostalCode")
    """The postal code of a customer address."""


class UpdateAddressDict(TypedDict):
    address1: NotRequired[str]
    address2: NotRequired[str]
    address3: NotRequired[str]
    address4: NotRequired[str]
    city: NotRequired[str]
    county: NotRequired[str]
    state: NotRequired[str]
    province: NotRequired[str]
    country: NotRequired[str]
    postal_code: NotRequired[str]
