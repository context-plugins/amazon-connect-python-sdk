from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.severity import SeverityOrStr
from .evaluation_form_validation_finding_item import (
    EvaluationFormValidationFindingItem,
    EvaluationFormValidationFindingItemDict,
)


class EvaluationFormValidationFinding(SdkBaseModel):
    issue_code: str = Field(alias="IssueCode")
    """A code that identifies the type of validation issue found."""

    items: Optional[list[EvaluationFormValidationFindingItem]] = Field(default=UNSET, alias="Items")
    """A list of evaluation form items affected by this finding."""

    description: str = Field(alias="Description")
    """A description of the validation issue."""

    suggestion: Optional[str] = Field(default=UNSET, alias="Suggestion")
    """A suggested fix for the validation issue."""

    severity: SeverityOrStr = Field(alias="Severity")
    """The severity of the finding. Valid values: WARNING, ERROR."""


class EvaluationFormValidationFindingDict(TypedDict):
    issue_code: str
    items: NotRequired[list[EvaluationFormValidationFindingItemDict]]
    description: str
    suggestion: NotRequired[str]
    severity: SeverityOrStr
