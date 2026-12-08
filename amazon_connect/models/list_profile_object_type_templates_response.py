from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_profile_object_type_template_item import (
    ListProfileObjectTypeTemplateItem,
    ListProfileObjectTypeTemplateItemDict,
)


class ListProfileObjectTypeTemplatesResponse(SdkBaseModel):
    items: Optional[list[ListProfileObjectTypeTemplateItem]] = Field(default=UNSET, alias="Items")
    """The list of ListProfileObjectType template instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from the previous ListObjectTypeTemplates API call."""


class ListProfileObjectTypeTemplatesResponseDict(TypedDict):
    items: NotRequired[list[ListProfileObjectTypeTemplateItemDict]]
    next_token: NotRequired[str]
