from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_types_selector import AttributeTypesSelector, AttributeTypesSelectorDict
from .conflict_resolution import ConflictResolution, ConflictResolutionDict
from .enums.status_amazon_connect_service_domain_api import StatusAmazonConnectServiceDomainApiOrStr
from .exporting_config import ExportingConfig, ExportingConfigDict
from .matching_rule import MatchingRule, MatchingRuleDict


class RuleBasedMatchingResponse(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """The flag that enables the rule-based matching process of duplicate profiles."""

    matching_rules: Optional[list[MatchingRule]] = Field(default=UNSET, alias="MatchingRules")
    """Configures how the rule-based matching process should match profiles. You can have up to 15 MatchingRule in the
    MatchingRules."""

    status: Optional[StatusAmazonConnectServiceDomainApiOrStr] = Field(default=UNSET, alias="Status")
    """PENDING The first status after configuration a rule-based matching rule. If it is an existing domain, the
    rule-based Identity Resolution waits one hour before creating the matching rule. If it is a new domain, the system
    will skip the PENDING stage. IN_PROGRESS The system is creating the rule-based matching rule. Under this status, the
    system is evaluating the existing data and you can no longer change the Rule-based matching configuration. ACTIVE
    The rule is ready to use. You can change the rule a day after the status is in ACTIVE."""

    max_allowed_rule_level_for_merging: Optional[int] = Field(default=UNSET, alias="MaxAllowedRuleLevelForMerging")
    """MatchingRule"""

    max_allowed_rule_level_for_matching: Optional[int] = Field(default=UNSET, alias="MaxAllowedRuleLevelForMatching")
    """Indicates the maximum allowed rule level."""

    attribute_types_selector: Optional[AttributeTypesSelector] = Field(default=UNSET, alias="AttributeTypesSelector")
    conflict_resolution: Optional[ConflictResolution] = Field(default=UNSET, alias="ConflictResolution")
    exporting_config: Optional[ExportingConfig] = Field(default=UNSET, alias="ExportingConfig")


class RuleBasedMatchingResponseDict(TypedDict):
    enabled: NotRequired[bool]
    matching_rules: NotRequired[list[MatchingRuleDict]]
    status: NotRequired[StatusAmazonConnectServiceDomainApiOrStr]
    max_allowed_rule_level_for_merging: NotRequired[int]
    max_allowed_rule_level_for_matching: NotRequired[int]
    attribute_types_selector: NotRequired[AttributeTypesSelectorDict]
    conflict_resolution: NotRequired[ConflictResolutionDict]
    exporting_config: NotRequired[ExportingConfigDict]
