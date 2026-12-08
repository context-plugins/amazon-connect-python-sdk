from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RelatedItemsConfiguration(SdkBaseModel):
    comment: Optional[bool] = UNSET
    """Whether to move Comment related items to the primary case."""

    connect_case: Optional[bool] = Field(default=UNSET, alias="connectCase")
    """Whether to move Case related items to the primary case. If the primary case already links to the same case, the
    secondary case's link is removed instead of moved."""

    contact: Optional[bool] = UNSET
    """Whether to move Contact related items to the primary case. If the same contact is related to both cases, the
    primary case keeps its related item and gets any tag keys that only the secondary case's related item has."""

    custom: Optional[bool] = UNSET
    """Whether to move Custom related items to the primary case."""


class RelatedItemsConfigurationDict(TypedDict):
    comment: NotRequired[bool]
    connect_case: NotRequired[bool]
    contact: NotRequired[bool]
    custom: NotRequired[bool]
