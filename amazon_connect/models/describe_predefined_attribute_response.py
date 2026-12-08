from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .predefined_attribute import PredefinedAttribute, PredefinedAttributeDict


class DescribePredefinedAttributeResponse(SdkBaseModel):
    predefined_attribute: Optional[PredefinedAttribute] = Field(default=UNSET, alias="PredefinedAttribute")


class DescribePredefinedAttributeResponseDict(TypedDict):
    predefined_attribute: NotRequired[PredefinedAttributeDict]
