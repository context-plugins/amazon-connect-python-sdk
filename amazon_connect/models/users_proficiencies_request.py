from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .user_proficiency import UserProficiency, UserProficiencyDict


class UsersProficienciesRequest(SdkBaseModel):
    user_proficiencies: list[UserProficiency] = Field(alias="UserProficiencies")
    """The proficiencies to be updated for the user. Proficiencies must first be associated to the user. You can do this
    using AssociateUserProficiencies API."""


class UsersProficienciesRequestDict(TypedDict):
    user_proficiencies: list[UserProficiencyDict]
