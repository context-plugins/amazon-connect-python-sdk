from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact import Contact, ContactDict


class DescribeContactResponse(SdkBaseModel):
    contact: Optional[Contact] = Field(default=UNSET, alias="Contact")


class DescribeContactResponseDict(TypedDict):
    contact: NotRequired[ContactDict]
