from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContactFlowsContentRequest(SdkBaseModel):
    content: str = Field(alias="Content")
    """The JSON string that represents the content of the flow. For an example, see Example flow in Connect Customer
    Flow language. Length Constraints: Minimum length of 1. Maximum length of 256000."""


class ContactFlowsContentRequestDict(TypedDict):
    content: str
