from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactLensRedactionConfiguration(SdkBaseModel):
    behavior: Optional[str] = Field(default=UNSET, alias="Behavior")
    """Specifies whether redaction is enabled for sensitive data, such as personal information, in the conversational
    analytics output. Valid values: Enable – Redaction is applied according to the other values in this object. Disable
    – Redaction is not applied, and all other values in this object are ignored."""

    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """The redaction policy that determines which versions of the transcript are stored. Valid values: None – No
    redaction is applied. RedactedOnly – Only the redacted transcript is stored. RedactedAndOriginal – Both the redacted
    and the original transcript are stored."""

    entities: Optional[list[str]] = Field(default=UNSET, alias="Entities")
    """The entity types to redact from the transcript (for example, NAME, EMAIL, ADDRESS)."""

    mask_mode: Optional[str] = Field(default=UNSET, alias="MaskMode")
    """How sensitive information is masked in the transcript. Valid values: PII – All redacted entities are replaced
    with the [PII] string. EntityType – All redacted entities are replaced with the label of the entity. For example,
    when the EMAIL entity is configured for redaction, emails in the transcript are replaced with the [EMAIL] string."""


class ContactLensRedactionConfigurationDict(TypedDict):
    behavior: NotRequired[str]
    policy: NotRequired[str]
    entities: NotRequired[list[str]]
    mask_mode: NotRequired[str]
