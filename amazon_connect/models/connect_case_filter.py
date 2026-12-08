from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectCaseFilter(SdkBaseModel):
    case_id: Optional[str] = Field(default=UNSET, alias="caseId")
    """A unique identifier of the case."""


class ConnectCaseFilterDict(TypedDict):
    case_id: NotRequired[str]
