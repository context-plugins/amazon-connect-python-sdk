from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .template_attributes import TemplateAttributes, TemplateAttributesDict


class TemplatedMessageConfig(SdkBaseModel):
    knowledge_base_id: str = Field(alias="KnowledgeBaseId")
    """The identifier of the knowledge base. Can be either the ID or the ARN. URLs cannot contain the ARN."""

    message_template_id: str = Field(alias="MessageTemplateId")
    """The identifier of the message template Id."""

    template_attributes: TemplateAttributes = Field(alias="TemplateAttributes")


class TemplatedMessageConfigDict(TypedDict):
    knowledge_base_id: str
    message_template_id: str
    template_attributes: TemplateAttributesDict
