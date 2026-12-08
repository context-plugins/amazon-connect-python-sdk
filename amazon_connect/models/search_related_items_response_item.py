from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .related_item_content import RelatedItemContent, RelatedItemContentDict
from .user_union import UserUnion, UserUnionDict


class SearchRelatedItemsResponseItem(SdkBaseModel):
    related_item_id: str = Field(alias="relatedItemId")
    """Unique identifier of a related item."""

    type_: str = Field(alias="type")
    """Type of a related item."""

    association_time: RFC3339DateTime = Field(alias="associationTime")
    """Time at which a related item was associated with a case."""

    content: RelatedItemContent
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that represent tags on a resource. Tags are used to organize, track, or control access
    for this resource."""

    performed_by: Optional[UserUnion] = Field(default=UNSET, alias="performedBy")
    """Exactly one member is set."""


class SearchRelatedItemsResponseItemDict(TypedDict):
    related_item_id: str
    type_: str
    association_time: RFC3339DateTime
    content: RelatedItemContentDict
    tags: NotRequired[dict[str, str]]
    performed_by: NotRequired[UserUnionDict]
