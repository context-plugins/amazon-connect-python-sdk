from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .expression import Expression, ExpressionDict
from .routing_criteria_input_step_expiry import RoutingCriteriaInputStepExpiry, RoutingCriteriaInputStepExpiryDict


class RoutingCriteriaInputStep(SdkBaseModel):
    expiry: Optional[RoutingCriteriaInputStepExpiry] = Field(default=UNSET, alias="Expiry")
    expression: Optional[Expression] = Field(default=UNSET, alias="Expression")


class RoutingCriteriaInputStepDict(TypedDict):
    expiry: NotRequired[RoutingCriteriaInputStepExpiryDict]
    expression: NotRequired[ExpressionDict]
