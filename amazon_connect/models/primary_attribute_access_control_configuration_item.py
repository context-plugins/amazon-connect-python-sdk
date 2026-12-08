from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .primary_attribute_value import PrimaryAttributeValue, PrimaryAttributeValueDict


class PrimaryAttributeAccessControlConfigurationItem(SdkBaseModel):
    primary_attribute_values: Optional[list[PrimaryAttributeValue]] = Field(
        default=UNSET, alias="PrimaryAttributeValues"
    )
    """The item's primary attribute values."""


class PrimaryAttributeAccessControlConfigurationItemDict(TypedDict):
    primary_attribute_values: NotRequired[list[PrimaryAttributeValueDict]]
