from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scan_direction import ScanDirectionOrStr
from .enums.sort_order_amazon_connect_service_participant_api import SortOrderAmazonConnectServiceParticipantApiOrStr
from .start_position import StartPosition, StartPositionDict


class ParticipantTranscriptRequest(SdkBaseModel):
    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The contactId from the current contact chain for which transcript is needed."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in the page. Default: 10."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token. Use the value returned previously in the next subsequent request to retrieve the next set
    of results."""

    scan_direction: Optional[ScanDirectionOrStr] = Field(default=UNSET, alias="ScanDirection")
    """The direction from StartPosition from which to retrieve message. Default: BACKWARD when no StartPosition is
    provided, FORWARD with StartPosition."""

    sort_order: Optional[SortOrderAmazonConnectServiceParticipantApiOrStr] = Field(default=UNSET, alias="SortOrder")
    """The sort order for the records. Default: DESCENDING."""

    start_position: Optional[StartPosition] = Field(default=UNSET, alias="StartPosition")


class ParticipantTranscriptRequestDict(TypedDict):
    contact_id: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    scan_direction: NotRequired[ScanDirectionOrStr]
    sort_order: NotRequired[SortOrderAmazonConnectServiceParticipantApiOrStr]
    start_position: NotRequired[StartPositionDict]
