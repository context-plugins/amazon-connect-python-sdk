from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CasesContact(SdkBaseModel):
    contact_arn: str = Field(alias="contactArn")
    """A unique identifier of a contact in Connect Customer."""


class CasesContactDict(TypedDict):
    contact_arn: str
