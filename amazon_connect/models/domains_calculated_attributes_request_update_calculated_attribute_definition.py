from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conditions import Conditions, ConditionsDict


class DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinition(SdkBaseModel):
    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of the calculated attribute."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the calculated attribute."""

    conditions: Optional[Conditions] = Field(default=UNSET, alias="Conditions")


class DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinitionDict(TypedDict):
    display_name: NotRequired[str]
    description: NotRequired[str]
    conditions: NotRequired[ConditionsDict]
