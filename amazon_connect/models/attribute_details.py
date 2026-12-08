from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .attribute_item import AttributeItem, AttributeItemDict


class AttributeDetails(SdkBaseModel):
    attributes: list[AttributeItem] = Field(alias="Attributes")
    """A list of attribute items specified in the mathematical expression."""

    expression: str = Field(alias="Expression")
    r"""Mathematical expression that is performed on attribute items provided in the attribute list. Each element in the
    expression should follow the structure of \"{ObjectTypeName.AttributeName}\"."""


class AttributeDetailsDict(TypedDict):
    attributes: list[AttributeItemDict]
    expression: str
