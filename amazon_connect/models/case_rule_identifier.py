from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CaseRuleIdentifier(SdkBaseModel):
    id: str
    """Unique identifier of a case rule."""


class CaseRuleIdentifierDict(TypedDict):
    id: str
