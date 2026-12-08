from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CaseSummary(SdkBaseModel):
    case_id: str = Field(alias="caseId")
    """A unique identifier of the case."""

    template_id: str = Field(alias="templateId")
    """A unique identifier of a template."""


class CaseSummaryDict(TypedDict):
    case_id: str
    template_id: str
