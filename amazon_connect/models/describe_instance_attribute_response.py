from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute import Attribute, AttributeDict


class DescribeInstanceAttributeResponse(SdkBaseModel):
    attribute: Optional[Attribute] = Field(default=UNSET, alias="Attribute")


class DescribeInstanceAttributeResponseDict(TypedDict):
    attribute: NotRequired[AttributeDict]
