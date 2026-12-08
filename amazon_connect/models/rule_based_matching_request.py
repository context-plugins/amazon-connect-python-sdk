from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_types_selector import AttributeTypesSelector, AttributeTypesSelectorDict
from .conflict_resolution import ConflictResolution, ConflictResolutionDict
from .exporting_config import ExportingConfig, ExportingConfigDict
from .matching_rule import MatchingRule, MatchingRuleDict


class RuleBasedMatchingRequest(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """The flag that enables the rule-based matching process of duplicate profiles."""

    matching_rules: Optional[list[MatchingRule]] = Field(default=UNSET, alias="MatchingRules")
    """Configures how the rule-based matching process should match profiles. You can have up to 15 MatchingRule in the
    MatchingRules."""

    max_allowed_rule_level_for_merging: Optional[int] = Field(default=UNSET, alias="MaxAllowedRuleLevelForMerging")
    """MatchingRule"""

    max_allowed_rule_level_for_matching: Optional[int] = Field(default=UNSET, alias="MaxAllowedRuleLevelForMatching")
    """Indicates the maximum allowed rule level."""

    attribute_types_selector: Optional[AttributeTypesSelector] = Field(default=UNSET, alias="AttributeTypesSelector")
    conflict_resolution: Optional[ConflictResolution] = Field(default=UNSET, alias="ConflictResolution")
    exporting_config: Optional[ExportingConfig] = Field(default=UNSET, alias="ExportingConfig")


class RuleBasedMatchingRequestDict(TypedDict):
    enabled: bool
    matching_rules: NotRequired[list[MatchingRuleDict]]
    max_allowed_rule_level_for_merging: NotRequired[int]
    max_allowed_rule_level_for_matching: NotRequired[int]
    attribute_types_selector: NotRequired[AttributeTypesSelectorDict]
    conflict_resolution: NotRequired[ConflictResolutionDict]
    exporting_config: NotRequired[ExportingConfigDict]
