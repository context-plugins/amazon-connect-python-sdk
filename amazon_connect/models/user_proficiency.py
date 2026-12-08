from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UserProficiency(SdkBaseModel):
    attribute_name: str = Field(alias="AttributeName")
    """The name of user's proficiency. You must use name of predefined attribute present in the Connect Customer
    instance."""

    attribute_value: str = Field(alias="AttributeValue")
    """The value of user's proficiency. You must use value of predefined attribute present in the Connect Customer
    instance."""

    level: float = Field(alias="Level")
    """The level of the proficiency. The valid values are 1, 2, 3, 4 and 5."""


class UserProficiencyDict(TypedDict):
    attribute_name: str
    attribute_value: str
    level: float
