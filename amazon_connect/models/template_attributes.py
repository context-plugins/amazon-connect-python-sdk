from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TemplateAttributes(SdkBaseModel):
    custom_attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="CustomAttributes")
    """An object that specifies the custom attributes values to use for variables in the message template. This object
    contains different categories of key-value pairs. Each key defines a variable or placeholder in the message
    template."""

    customer_profile_attributes: Optional[str] = Field(default=UNSET, alias="CustomerProfileAttributes")
    """An object that specifies the customer profile attributes values to use for variables in the message template.
    This object contains different categories of key-value pairs. Each key defines a variable or placeholder in the
    message template."""


class TemplateAttributesDict(TypedDict):
    custom_attributes: NotRequired[dict[str, str]]
    customer_profile_attributes: NotRequired[str]
