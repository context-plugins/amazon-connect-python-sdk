from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_propagation_configuration import TagPropagationConfiguration, TagPropagationConfigurationDict


class TemplateSummary(SdkBaseModel):
    template_id: str = Field(alias="templateId")
    """The unique identifier for the template."""

    template_arn: str = Field(alias="templateArn")
    """The Amazon Resource Name (ARN) of the template."""

    name: str
    """The template name."""

    status: str
    """The status of the template."""

    tag_propagation_configurations: Optional[list[TagPropagationConfiguration]] = Field(
        default=UNSET, alias="tagPropagationConfigurations"
    )
    """Defines tag propagation configuration for resources created within a domain. Tags specified here will be
    automatically applied to resources being created for the specified resource type."""


class TemplateSummaryDict(TypedDict):
    template_id: str
    template_arn: str
    name: str
    status: str
    tag_propagation_configurations: NotRequired[list[TagPropagationConfigurationDict]]
