from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactEvaluationAttributeValue(SdkBaseModel):
    string_value: Optional[str] = Field(default=UNSET, alias="StringValue")
    """A string value for the attribute."""


class ContactEvaluationAttributeValueDict(TypedDict):
    string_value: NotRequired[str]
