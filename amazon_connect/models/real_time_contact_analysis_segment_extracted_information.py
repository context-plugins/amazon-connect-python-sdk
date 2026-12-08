from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.failure_code_real_time_contact_analysis_segment_extracted_information import (
    FailureCodeRealTimeContactAnalysisSegmentExtractedInformationOrStr,
)
from .real_time_contact_analysis_extracted_information_value import (
    RealTimeContactAnalysisExtractedInformationValue,
    RealTimeContactAnalysisExtractedInformationValueDict,
)


class RealTimeContactAnalysisSegmentExtractedInformation(SdkBaseModel):
    extraction_definition_id: str = Field(alias="ExtractionDefinitionId")
    """The identifier of the extraction definition that produced this result."""

    extraction_definition_name: str = Field(alias="ExtractionDefinitionName")
    """The name of the extraction definition that produced this result."""

    extraction_definition_display_label: Optional[str] = Field(default=UNSET, alias="ExtractionDefinitionDisplayLabel")
    """The display label of the extraction definition that produced this result."""

    extracted_values: Optional[list[RealTimeContactAnalysisExtractedInformationValue]] = Field(
        default=UNSET, alias="ExtractedValues"
    )
    """The list of values extracted from the conversation for this extraction definition. This field is empty when a
    FailureCode is present."""

    failure_code: Optional[FailureCodeRealTimeContactAnalysisSegmentExtractedInformationOrStr] = Field(
        default=UNSET, alias="FailureCode"
    )
    """If the information failed to be extracted, one of the following failure codes occurs: QUOTA_EXCEEDED: The number
    of concurrent analytics jobs reached your service quota. INSUFFICIENT_CONVERSATION_CONTENT: Information extraction
    requires a conversation with at least one turn from each participant. FAILED_SAFETY_GUIDELINES: The extracted
    information cannot be provided because it failed to meet system safety guidelines. INTERNAL_ERROR: Internal system
    error. MAX_PACKAGE_FEATURE_ONLY: Information extraction is only available in Amazon Connect Customer instances."""


class RealTimeContactAnalysisSegmentExtractedInformationDict(TypedDict):
    extraction_definition_id: str
    extraction_definition_name: str
    extraction_definition_display_label: NotRequired[str]
    extracted_values: NotRequired[list[RealTimeContactAnalysisExtractedInformationValueDict]]
    failure_code: NotRequired[FailureCodeRealTimeContactAnalysisSegmentExtractedInformationOrStr]
