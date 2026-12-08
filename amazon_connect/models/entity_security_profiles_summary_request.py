from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.entity_type_user import EntityTypeUserOrStr


class EntitySecurityProfilesSummaryRequest(SdkBaseModel):
    entity_type: EntityTypeUserOrStr = Field(alias="EntityType")
    """Only supported type is AI_AGENT."""

    entity_arn: str = Field(alias="EntityArn")
    """ARN of a Q in Connect AI Agent."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return per page. The default MaxResult size is 100."""


class EntitySecurityProfilesSummaryRequestDict(TypedDict):
    entity_type: EntityTypeUserOrStr
    entity_arn: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
