from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UserProficiencyDisassociate(SdkBaseModel):
    attribute_name: str = Field(alias="AttributeName")
    """The name of user's proficiency."""

    attribute_value: str = Field(alias="AttributeValue")
    """The value of user's proficiency."""


class UserProficiencyDisassociateDict(TypedDict):
    attribute_name: str
    attribute_value: str
