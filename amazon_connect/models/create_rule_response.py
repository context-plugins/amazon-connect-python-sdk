from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateRuleResponse(SdkBaseModel):
    rule_arn: str = Field(alias="RuleArn")
    """The Amazon Resource Name (ARN) of the rule."""

    rule_id: str = Field(alias="RuleId")
    """A unique identifier for the rule."""


class CreateRuleResponseDict(TypedDict):
    rule_arn: str
    rule_id: str
