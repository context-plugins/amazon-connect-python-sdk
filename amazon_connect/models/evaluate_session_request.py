from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EvaluateSessionRequest(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain where the session started."""

    session_name_or_id: str = Field(alias="SessionNameOrId")
    """The session identifier, or name of the session, that you want to evaluate. In Voice ID integration, this is the
    Contact-Id."""


class EvaluateSessionRequestDict(TypedDict):
    domain_id: str
    session_name_or_id: str
