from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CaseRuleError(SdkBaseModel):
    id: str
    """The case rule identifier that caused the error."""

    error_code: str = Field(alias="errorCode")
    """Error code from getting a case rule."""

    message: Optional[str] = UNSET
    """Error message from getting a case rule."""


class CaseRuleErrorDict(TypedDict):
    id: str
    error_code: str
    message: NotRequired[str]
