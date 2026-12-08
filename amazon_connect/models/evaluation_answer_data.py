from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluationAnswerData(SdkBaseModel):
    """Exactly one member is set."""

    string_value: Optional[str] = Field(default=UNSET, alias="StringValue")
    """The string value for an answer in a contact evaluation."""

    numeric_value: Optional[float] = Field(default=UNSET, alias="NumericValue")
    """The numeric value for an answer in a contact evaluation."""

    string_values: Optional[list[str]] = Field(default=UNSET, alias="StringValues")
    """String values provided as answers to evaluation questions."""

    date_time_value: Optional[str] = Field(default=UNSET, alias="DateTimeValue")
    """Date and time value provided as an answer to an evaluation question."""

    not_applicable: Optional[bool] = Field(default=UNSET, alias="NotApplicable")
    """The flag to mark the question as not applicable."""


class EvaluationAnswerDataDict(TypedDict):
    string_value: NotRequired[str]
    numeric_value: NotRequired[float]
    string_values: NotRequired[list[str]]
    date_time_value: NotRequired[str]
    not_applicable: NotRequired[bool]
