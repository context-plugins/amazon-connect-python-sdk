from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .extraction_definition_summary import ExtractionDefinitionSummary, ExtractionDefinitionSummaryDict


class ListExtractionDefinitionsResponse(SdkBaseModel):
    extraction_definition_summary_list: list[ExtractionDefinitionSummary] = Field(
        alias="ExtractionDefinitionSummaryList"
    )
    """Information about the extraction definitions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListExtractionDefinitionsResponseDict(TypedDict):
    extraction_definition_summary_list: list[ExtractionDefinitionSummaryDict]
    next_token: NotRequired[str]
