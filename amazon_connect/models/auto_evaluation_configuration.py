from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutoEvaluationConfiguration(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Whether automated evaluations are enabled."""


class AutoEvaluationConfigurationDict(TypedDict):
    enabled: bool
