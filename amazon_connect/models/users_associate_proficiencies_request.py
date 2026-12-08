from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .user_proficiency import UserProficiency, UserProficiencyDict


class UsersAssociateProficienciesRequest(SdkBaseModel):
    user_proficiencies: list[UserProficiency] = Field(alias="UserProficiencies")
    """The proficiencies to associate with the user."""


class UsersAssociateProficienciesRequestDict(TypedDict):
    user_proficiencies: list[UserProficiencyDict]
