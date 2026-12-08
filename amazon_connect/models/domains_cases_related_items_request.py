from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .related_item_input_content import RelatedItemInputContent, RelatedItemInputContentDict
from .user_union import UserUnion, UserUnionDict


class DomainsCasesRelatedItemsRequest(SdkBaseModel):
    type_: str = Field(alias="type")
    """The type of a related item."""

    content: RelatedItemInputContent
    """Exactly one member is set."""

    performed_by: Optional[UserUnion] = Field(default=UNSET, alias="performedBy")
    """Exactly one member is set."""


class DomainsCasesRelatedItemsRequestDict(TypedDict):
    type_: str
    content: RelatedItemInputContentDict
    performed_by: NotRequired[UserUnionDict]
