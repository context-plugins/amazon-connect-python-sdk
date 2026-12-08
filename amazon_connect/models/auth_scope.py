from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuthScope(SdkBaseModel):
    security_profile_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityProfileIds")
    """The list of security profile identifiers to scope the session to. Maximum of 10 security profiles."""

    entity_type: Literal["CUSTOMER_PROFILE"] = Field(default="CUSTOMER_PROFILE", alias="EntityType")
    """The type of entity to scope the session to."""

    entity_id: Optional[str] = Field(default=UNSET, alias="EntityId")
    """The identifier of the entity to scope the session to."""

    domain_name: Optional[str] = Field(default=UNSET, alias="DomainName")
    """The name of the Customer Profiles domain to scope the session to."""


class AuthScopeDict(TypedDict):
    security_profile_ids: NotRequired[list[str]]
    entity_type: Literal["CUSTOMER_PROFILE"]
    entity_id: NotRequired[str]
    domain_name: NotRequired[str]
