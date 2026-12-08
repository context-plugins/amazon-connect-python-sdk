from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.entity_type import EntityTypeOrStr


class CreateAuthCodeResponse(SdkBaseModel):
    auth_code: Optional[str] = Field(default=UNSET, alias="AuthCode")
    """The authorization code to use for establishing a session."""

    session_id: Optional[str] = Field(default=UNSET, alias="SessionId")
    """The identifier of the session created with the authorization code."""

    entity_type: Optional[EntityTypeOrStr] = Field(default=UNSET, alias="EntityType")
    """The type of entity associated with the authorization code."""

    entity_id: Optional[str] = Field(default=UNSET, alias="EntityId")
    """The identifier of the entity associated with the authorization code."""


class CreateAuthCodeResponseDict(TypedDict):
    auth_code: NotRequired[str]
    session_id: NotRequired[str]
    entity_type: NotRequired[EntityTypeOrStr]
    entity_id: NotRequired[str]
