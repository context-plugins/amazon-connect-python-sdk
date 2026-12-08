from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain import Domain, DomainDict


class VoiceidUpdateDomainResponse(SdkBaseModel):
    domain: Optional[Domain] = Field(default=UNSET, alias="Domain")


class VoiceidUpdateDomainResponseDict(TypedDict):
    domain: NotRequired[DomainDict]
