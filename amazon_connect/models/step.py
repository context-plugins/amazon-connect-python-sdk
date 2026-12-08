from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_step import StatusStepOrStr
from .expiry import Expiry, ExpiryDict
from .expression import Expression, ExpressionDict


class Step(SdkBaseModel):
    expiry: Optional[Expiry] = Field(default=UNSET, alias="Expiry")
    expression: Optional[Expression] = Field(default=UNSET, alias="Expression")
    status: Optional[StatusStepOrStr] = Field(default=UNSET, alias="Status")
    """Represents status of the Routing step."""


class StepDict(TypedDict):
    expiry: NotRequired[ExpiryDict]
    expression: NotRequired[ExpressionDict]
    status: NotRequired[StatusStepOrStr]
