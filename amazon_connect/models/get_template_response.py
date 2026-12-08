from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .layout_configuration import LayoutConfiguration, LayoutConfigurationDict
from .required_field import RequiredField, RequiredFieldDict
from .tag_propagation_configuration import TagPropagationConfiguration, TagPropagationConfigurationDict
from .template_rule import TemplateRule, TemplateRuleDict


class GetTemplateResponse(SdkBaseModel):
    template_id: str = Field(alias="templateId")
    """A unique identifier of a template."""

    template_arn: str = Field(alias="templateArn")
    """The Amazon Resource Name (ARN) of the template."""

    name: str
    """The name of the template."""

    description: Optional[str] = UNSET
    """A brief description of the template."""

    layout_configuration: Optional[LayoutConfiguration] = Field(default=UNSET, alias="layoutConfiguration")
    required_fields: Optional[list[RequiredField]] = Field(default=UNSET, alias="requiredFields")
    """A list of fields that must contain a value for a case to be successfully created with this template."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that represent tags on a resource. Tags are used to organize, track, or control access
    for this resource."""

    status: str
    """The status of the template."""

    deleted: Optional[bool] = UNSET
    """Denotes whether or not the resource has been deleted."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdTime")
    """Timestamp at which the resource was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedTime")
    """Timestamp at which the resource was created or last modified."""

    rules: Optional[list[TemplateRule]] = UNSET
    """A list of case rules (also known as case field conditions) on a template."""

    tag_propagation_configurations: Optional[list[TagPropagationConfiguration]] = Field(
        default=UNSET, alias="tagPropagationConfigurations"
    )
    """Defines tag propagation configuration for resources created within a domain. Tags specified here will be
    automatically applied to resources being created for the specified resource type."""


class GetTemplateResponseDict(TypedDict):
    template_id: str
    template_arn: str
    name: str
    description: NotRequired[str]
    layout_configuration: NotRequired[LayoutConfigurationDict]
    required_fields: NotRequired[list[RequiredFieldDict]]
    tags: NotRequired[dict[str, str]]
    status: str
    deleted: NotRequired[bool]
    created_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
    rules: NotRequired[list[TemplateRuleDict]]
    tag_propagation_configurations: NotRequired[list[TagPropagationConfigurationDict]]
