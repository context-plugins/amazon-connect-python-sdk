from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SegmentType(str, Enum):
    TRANSCRIPT = "Transcript"
    CATEGORIES = "Categories"
    ISSUES = "Issues"
    EVENT = "Event"
    ATTACHMENTS = "Attachments"
    POST_CONTACT_SUMMARY = "PostContactSummary"
    EXTRACTED_INFORMATION = "ExtractedInformation"

    __str__ = str.__str__


SegmentTypeOrStr: TypeAlias = Annotated[SegmentType | str, open_enum_validator(SegmentType)]
