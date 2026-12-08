from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute import Attribute, AttributeDict


class ListInstanceAttributesResponse(SdkBaseModel):
    attributes: Optional[list[Attribute]] = Field(default=UNSET, alias="Attributes")
    """The attribute types."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListInstanceAttributesResponseDict(TypedDict):
    attributes: NotRequired[list[AttributeDict]]
    next_token: NotRequired[str]
