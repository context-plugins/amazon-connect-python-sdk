from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .quick_connect_contact_data import QuickConnectContactData, QuickConnectContactDataDict


class NextContactMetadata(SdkBaseModel):
    """Exactly one member is set."""

    quick_connect_contact_data: Optional[QuickConnectContactData] = Field(
        default=UNSET, alias="QuickConnectContactData"
    )


class NextContactMetadataDict(TypedDict):
    quick_connect_contact_data: NotRequired[QuickConnectContactDataDict]
