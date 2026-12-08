from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rule import Rule, RuleDict


class DescribeRuleResponse(SdkBaseModel):
    rule: Rule = Field(alias="Rule")


class DescribeRuleResponseDict(TypedDict):
    rule: RuleDict
