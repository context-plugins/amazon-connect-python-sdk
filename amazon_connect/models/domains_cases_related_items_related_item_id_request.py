from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .related_item_update_content import RelatedItemUpdateContent, RelatedItemUpdateContentDict
from .user_union import UserUnion, UserUnionDict


class DomainsCasesRelatedItemsRelatedItemIdRequest(SdkBaseModel):
    content: RelatedItemUpdateContent
    """Exactly one member is set."""

    performed_by: Optional[UserUnion] = Field(default=UNSET, alias="performedBy")
    """Exactly one member is set."""


class DomainsCasesRelatedItemsRelatedItemIdRequestDict(TypedDict):
    content: RelatedItemUpdateContentDict
    performed_by: NotRequired[UserUnionDict]
