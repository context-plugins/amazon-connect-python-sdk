from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TemplateRule(SdkBaseModel):
    case_rule_id: str = Field(alias="caseRuleId")
    """Unique identifier of a case rule."""

    field_id: Optional[str] = Field(default=UNSET, alias="fieldId")
    """Unique identifier of a field."""


class TemplateRuleDict(TypedDict):
    case_rule_id: str
    field_id: NotRequired[str]
