from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainsEventStreamsRequest(SdkBaseModel):
    uri: str = Field(alias="Uri")
    """The StreamARN of the destination to deliver profile events to. For example,
    arn:aws:kinesis:region:account-id:stream/stream-name"""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class DomainsEventStreamsRequestDict(TypedDict):
    uri: str
    tags: NotRequired[dict[str, str]]
