from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConnectCaseInputContent(SdkBaseModel):
    case_id: str = Field(alias="caseId")
    """A unique identifier of the case."""


class ConnectCaseInputContentDict(TypedDict):
    case_id: str
