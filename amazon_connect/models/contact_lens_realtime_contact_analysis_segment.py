from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .categories import Categories, CategoriesDict
from .contact_lens_transcript import ContactLensTranscript, ContactLensTranscriptDict
from .extracted_information import ExtractedInformation, ExtractedInformationDict
from .post_contact_summary import PostContactSummary, PostContactSummaryDict


class ContactLensRealtimeContactAnalysisSegment(SdkBaseModel):
    transcript: Optional[ContactLensTranscript] = Field(default=UNSET, alias="Transcript")
    categories: Optional[Categories] = Field(default=UNSET, alias="Categories")
    post_contact_summary: Optional[PostContactSummary] = Field(default=UNSET, alias="PostContactSummary")
    extracted_information: Optional[ExtractedInformation] = Field(default=UNSET, alias="ExtractedInformation")


class ContactLensRealtimeContactAnalysisSegmentDict(TypedDict):
    transcript: NotRequired[ContactLensTranscriptDict]
    categories: NotRequired[CategoriesDict]
    post_contact_summary: NotRequired[PostContactSummaryDict]
    extracted_information: NotRequired[ExtractedInformationDict]
