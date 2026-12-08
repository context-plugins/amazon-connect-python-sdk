from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.behavior import BehaviorOrStr
from .enums.mask_mode import MaskModeOrStr
from .enums.policy import PolicyOrStr


class RedactionConfiguration(SdkBaseModel):
    behavior: BehaviorOrStr = Field(alias="Behavior")
    """Controls whether redaction is applied to the analytics output. Valid values: Enable | Disable."""

    policy: PolicyOrStr = Field(alias="Policy")
    """The redaction output policy that determines which versions of the transcript are stored. Valid values: None |
    RedactedOnly | RedactedAndOriginal."""

    entities: Optional[list[str]] = Field(default=UNSET, alias="Entities")
    """The list of PII entity types to redact from the transcript (for example, NAME, ADDRESS, CREDIT_DEBIT_NUMBER)."""

    mask_mode: Optional[MaskModeOrStr] = Field(default=UNSET, alias="MaskMode")
    """The masking mode that determines how redacted content is replaced in the output. Valid values: PII (replaces with
    the literal string [PII]) | EntityType (replaces with the entity type name, for example [NAME])."""


class RedactionConfigurationDict(TypedDict):
    behavior: BehaviorOrStr
    policy: PolicyOrStr
    entities: NotRequired[list[str]]
    mask_mode: NotRequired[MaskModeOrStr]
