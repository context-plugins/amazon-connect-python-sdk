from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_search_condition import TagSearchCondition, TagSearchConditionDict


class ResourceTagsSearchCriteria(SdkBaseModel):
    tag_search_condition: Optional[TagSearchCondition] = Field(default=UNSET, alias="TagSearchCondition")


class ResourceTagsSearchCriteriaDict(TypedDict):
    tag_search_condition: NotRequired[TagSearchConditionDict]
