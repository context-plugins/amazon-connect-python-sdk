from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .case_event_included_data import CaseEventIncludedData, CaseEventIncludedDataDict
from .related_item_event_included_data import RelatedItemEventIncludedData, RelatedItemEventIncludedDataDict


class EventIncludedData(SdkBaseModel):
    case_data: Optional[CaseEventIncludedData] = Field(default=UNSET, alias="caseData")
    related_item_data: Optional[RelatedItemEventIncludedData] = Field(default=UNSET, alias="relatedItemData")


class EventIncludedDataDict(TypedDict):
    case_data: NotRequired[CaseEventIncludedDataDict]
    related_item_data: NotRequired[RelatedItemEventIncludedDataDict]
