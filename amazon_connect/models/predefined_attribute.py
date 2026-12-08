from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .predefined_attribute_configuration import PredefinedAttributeConfiguration, PredefinedAttributeConfigurationDict
from .predefined_attribute_values import PredefinedAttributeValues, PredefinedAttributeValuesDict


class PredefinedAttribute(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the predefined attribute."""

    values: Optional[PredefinedAttributeValues] = Field(default=UNSET, alias="Values")
    """Exactly one member is set."""

    purposes: Optional[list[str]] = Field(default=UNSET, alias="Purposes")
    """Values that enable you to categorize your predefined attributes. You can use them in custom UI elements across
    the Connect Customer admin website."""

    attribute_configuration: Optional[PredefinedAttributeConfiguration] = Field(
        default=UNSET, alias="AttributeConfiguration"
    )
    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """Last modified time."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """Last modified region."""


class PredefinedAttributeDict(TypedDict):
    name: NotRequired[str]
    values: NotRequired[PredefinedAttributeValuesDict]
    purposes: NotRequired[list[str]]
    attribute_configuration: NotRequired[PredefinedAttributeConfigurationDict]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
