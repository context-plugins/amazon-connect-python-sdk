from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateProfileResponse(SdkBaseModel):
    profile_id: str = Field(alias="ProfileId")
    """The unique identifier of a customer profile."""


class UpdateProfileResponseDict(TypedDict):
    profile_id: str
