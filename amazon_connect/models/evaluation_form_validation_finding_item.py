from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluationFormValidationFindingItem(SdkBaseModel):
    ref_id: Optional[str] = Field(default=UNSET, alias="RefId")
    """The identifier of the evaluation form item (question or section) affected by the finding."""

    property: Optional[str] = Field(default=UNSET, alias="Property")
    """The specific property of the evaluation form item that the finding relates to."""


class EvaluationFormValidationFindingItemDict(TypedDict):
    ref_id: NotRequired[str]
    property: NotRequired[str]
