from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .user_proficiency_disassociate import UserProficiencyDisassociate, UserProficiencyDisassociateDict


class UsersDisassociateProficienciesRequest(SdkBaseModel):
    user_proficiencies: list[UserProficiencyDisassociate] = Field(alias="UserProficiencies")
    """The proficiencies to disassociate from the user."""


class UsersDisassociateProficienciesRequestDict(TypedDict):
    user_proficiencies: list[UserProficiencyDisassociateDict]
