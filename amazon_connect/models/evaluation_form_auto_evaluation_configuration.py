from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EvaluationFormAutoEvaluationConfiguration(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """When automated evaluation is enabled."""


class EvaluationFormAutoEvaluationConfigurationDict(TypedDict):
    enabled: bool
