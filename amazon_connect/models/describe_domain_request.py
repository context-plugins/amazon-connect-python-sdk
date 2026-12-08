from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeDomainRequest(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain that you are describing."""


class DescribeDomainRequestDict(TypedDict):
    domain_id: str
