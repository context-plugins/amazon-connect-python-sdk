from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetCalculatedAttributeForProfileError(SdkBaseModel):
    code: str = Field(alias="Code")
    """Status code for why a specific profile and calculated attribute failed."""

    message: str = Field(alias="Message")
    """Message describing why a specific profile and calculated attribute failed."""

    profile_id: str = Field(alias="ProfileId")
    """The profile id that failed."""


class BatchGetCalculatedAttributeForProfileErrorDict(TypedDict):
    code: str
    message: str
    profile_id: str
