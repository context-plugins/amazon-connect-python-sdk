from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .input_predefined_attribute_configuration import (
    InputPredefinedAttributeConfiguration,
    InputPredefinedAttributeConfigurationDict,
)
from .predefined_attribute_values import PredefinedAttributeValues, PredefinedAttributeValuesDict


class PredefinedAttributesRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the predefined attribute."""

    values: Optional[PredefinedAttributeValues] = Field(default=UNSET, alias="Values")
    """Exactly one member is set."""

    purposes: Optional[list[str]] = Field(default=UNSET, alias="Purposes")
    """Values that enable you to categorize your predefined attributes. You can use them in custom UI elements across
    the Connect Customer admin website."""

    attribute_configuration: Optional[InputPredefinedAttributeConfiguration] = Field(
        default=UNSET, alias="AttributeConfiguration"
    )


class PredefinedAttributesRequestDict(TypedDict):
    name: str
    values: NotRequired[PredefinedAttributeValuesDict]
    purposes: NotRequired[list[str]]
    attribute_configuration: NotRequired[InputPredefinedAttributeConfigurationDict]
