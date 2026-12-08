from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attachment_reference import AttachmentReference, AttachmentReferenceDict
from .contact_analysis_reference import ContactAnalysisReference, ContactAnalysisReferenceDict
from .date_reference import DateReference, DateReferenceDict
from .email_message_reference import EmailMessageReference, EmailMessageReferenceDict
from .email_reference import EmailReference, EmailReferenceDict
from .number_reference import NumberReference, NumberReferenceDict
from .string_reference import StringReference, StringReferenceDict
from .url_reference import UrlReference, UrlReferenceDict


class ReferenceSummary(SdkBaseModel):
    """Exactly one member is set."""

    url: Optional[UrlReference] = Field(default=UNSET, alias="Url")
    attachment: Optional[AttachmentReference] = Field(default=UNSET, alias="Attachment")
    email_message: Optional[EmailMessageReference] = Field(default=UNSET, alias="EmailMessage")
    email_message_redacted: Optional[EmailMessageReference] = Field(default=UNSET, alias="EmailMessageRedacted")
    email_message_plain_text: Optional[EmailMessageReference] = Field(default=UNSET, alias="EmailMessagePlainText")
    email_message_plain_text_redacted: Optional[EmailMessageReference] = Field(
        default=UNSET, alias="EmailMessagePlainTextRedacted"
    )
    string: Optional[StringReference] = Field(default=UNSET, alias="String")
    number: Optional[NumberReference] = Field(default=UNSET, alias="Number")
    date: Optional[DateReference] = Field(default=UNSET, alias="Date")
    email: Optional[EmailReference] = Field(default=UNSET, alias="Email")
    contact_analysis: Optional[ContactAnalysisReference] = Field(default=UNSET, alias="ContactAnalysis")


class ReferenceSummaryDict(TypedDict):
    url: NotRequired[UrlReferenceDict]
    attachment: NotRequired[AttachmentReferenceDict]
    email_message: NotRequired[EmailMessageReferenceDict]
    email_message_redacted: NotRequired[EmailMessageReferenceDict]
    email_message_plain_text: NotRequired[EmailMessageReferenceDict]
    email_message_plain_text_redacted: NotRequired[EmailMessageReferenceDict]
    string: NotRequired[StringReferenceDict]
    number: NotRequired[NumberReferenceDict]
    date: NotRequired[DateReferenceDict]
    email: NotRequired[EmailReferenceDict]
    contact_analysis: NotRequired[ContactAnalysisReferenceDict]
