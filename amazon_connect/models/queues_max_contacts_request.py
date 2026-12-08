from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueuesMaxContactsRequest(SdkBaseModel):
    max_contacts: Optional[int] = Field(default=UNSET, alias="MaxContacts")
    """The maximum number of contacts that can be in the queue before it is considered full."""


class QueuesMaxContactsRequestDict(TypedDict):
    max_contacts: NotRequired[int]
