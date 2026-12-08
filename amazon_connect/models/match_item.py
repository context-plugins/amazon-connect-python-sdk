from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MatchItem(SdkBaseModel):
    match_id: Optional[str] = Field(default=UNSET, alias="MatchId")
    """The unique identifiers for this group of profiles that match."""

    profile_ids: Optional[list[str]] = Field(default=UNSET, alias="ProfileIds")
    """A list of identifiers for profiles that match."""

    confidence_score: Optional[float] = Field(default=UNSET, alias="ConfidenceScore")
    """A number between 0 and 1, where a higher score means higher similarity. Examining match confidence scores lets
    you distinguish between groups of similar records in which the system is highly confident (which you may decide to
    merge), groups of similar records about which the system is uncertain (which you may decide to have reviewed by a
    human), and groups of similar records that the system deems to be unlikely (which you may decide to reject). Given
    confidence scores vary as per the data input, it should not be used an absolute measure of matching quality."""


class MatchItemDict(TypedDict):
    match_id: NotRequired[str]
    profile_ids: NotRequired[list[str]]
    confidence_score: NotRequired[float]
