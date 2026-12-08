from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.entity_type_user import EntityTypeUserOrStr
from .security_profile_item import SecurityProfileItem, SecurityProfileItemDict


class DisassociateSecurityProfilesRequest(SdkBaseModel):
    security_profiles: list[SecurityProfileItem] = Field(alias="SecurityProfiles")
    """List of Security Profile Object."""

    entity_type: EntityTypeUserOrStr = Field(alias="EntityType")
    """Only supported type is AI_AGENT."""

    entity_arn: str = Field(alias="EntityArn")
    """ARN of a Q in Connect AI Agent."""


class DisassociateSecurityProfilesRequestDict(TypedDict):
    security_profiles: list[SecurityProfileItemDict]
    entity_type: EntityTypeUserOrStr
    entity_arn: str
