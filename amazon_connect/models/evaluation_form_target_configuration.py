from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.contact_interaction_type import ContactInteractionTypeOrStr


class EvaluationFormTargetConfiguration(SdkBaseModel):
    contact_interaction_type: ContactInteractionTypeOrStr = Field(alias="ContactInteractionType")
    """The contact interaction type for this evaluation form."""


class EvaluationFormTargetConfigurationDict(TypedDict):
    contact_interaction_type: ContactInteractionTypeOrStr
