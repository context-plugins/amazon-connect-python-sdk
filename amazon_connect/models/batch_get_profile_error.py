from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetProfileError(SdkBaseModel):
    code: str = Field(alias="Code")
    """Status code for why a specific profile failed."""

    message: str = Field(alias="Message")
    """Message describing why a specific profile failed."""

    profile_id: str = Field(alias="ProfileId")
    """The profile id that failed."""


class BatchGetProfileErrorDict(TypedDict):
    code: str
    message: str
    profile_id: str
