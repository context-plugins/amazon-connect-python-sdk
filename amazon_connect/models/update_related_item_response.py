from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .related_item_content import RelatedItemContent, RelatedItemContentDict
from .user_union import UserUnion, UserUnionDict


class UpdateRelatedItemResponse(SdkBaseModel):
    related_item_id: str = Field(alias="relatedItemId")
    """The unique identifier of the updated related item."""

    related_item_arn: str = Field(alias="relatedItemArn")
    """The Amazon Resource Name (ARN) of the updated related item."""

    type_: str = Field(alias="type")
    """Type of the updated related item."""

    content: RelatedItemContent
    """Exactly one member is set."""

    association_time: RFC3339DateTime = Field(alias="associationTime")
    """Time at which the related item was associated with the case."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that represent tags on a resource. Tags are used to organize, track, or control access
    for this resource."""

    last_updated_user: Optional[UserUnion] = Field(default=UNSET, alias="lastUpdatedUser")
    """Exactly one member is set."""

    created_by: Optional[UserUnion] = Field(default=UNSET, alias="createdBy")
    """Exactly one member is set."""


class UpdateRelatedItemResponseDict(TypedDict):
    related_item_id: str
    related_item_arn: str
    type_: str
    content: RelatedItemContentDict
    association_time: RFC3339DateTime
    tags: NotRequired[dict[str, str]]
    last_updated_user: NotRequired[UserUnionDict]
    created_by: NotRequired[UserUnionDict]
