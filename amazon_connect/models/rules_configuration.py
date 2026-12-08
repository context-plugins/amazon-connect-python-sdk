from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.behavior_rules_configuration import BehaviorRulesConfigurationOrStr


class RulesConfiguration(SdkBaseModel):
    behavior: Optional[BehaviorRulesConfigurationOrStr] = Field(default=UNSET, alias="Behavior")
    """Controls whether Contact Lens rules are evaluated for the contact. Valid values: Enable | Disable."""


class RulesConfigurationDict(TypedDict):
    behavior: NotRequired[BehaviorRulesConfigurationOrStr]
