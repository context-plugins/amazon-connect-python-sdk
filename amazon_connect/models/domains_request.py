from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DomainsRequest(SdkBaseModel):
    name: str
    """The name for your Cases domain. It must be unique for your Amazon Web Services account."""


class DomainsRequestDict(TypedDict):
    name: str
