from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .layout_configuration import LayoutConfiguration, LayoutConfigurationDict
from .required_field import RequiredField, RequiredFieldDict
from .tag_propagation_configuration import TagPropagationConfiguration, TagPropagationConfigurationDict
from .template_rule import TemplateRule, TemplateRuleDict


class DomainsTemplatesRequestUpdateTemplate(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the template. It must be unique per domain."""

    description: Optional[str] = UNSET
    """A brief description of the template."""

    layout_configuration: Optional[LayoutConfiguration] = Field(default=UNSET, alias="layoutConfiguration")
    required_fields: Optional[list[RequiredField]] = Field(default=UNSET, alias="requiredFields")
    """A list of fields that must contain a value for a case to be successfully created with this template. To require a
    Customer Profile when creating cases, include customer_id in this list. If customer_id is omitted, the Customer
    Profile field is optional and can be added, changed, or removed after case creation."""

    status: Optional[str] = UNSET
    """The status of the template."""

    rules: Optional[list[TemplateRule]] = UNSET
    """A list of case rules (also known as case field conditions) on a template."""

    tag_propagation_configurations: Optional[list[TagPropagationConfiguration]] = Field(
        default=UNSET, alias="tagPropagationConfigurations"
    )
    """Defines tag propagation configuration for resources created within a domain. Tags specified here will be
    automatically applied to resources being created for the specified resource type."""


class DomainsTemplatesRequestUpdateTemplateDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    layout_configuration: NotRequired[LayoutConfigurationDict]
    required_fields: NotRequired[list[RequiredFieldDict]]
    status: NotRequired[str]
    rules: NotRequired[list[TemplateRuleDict]]
    tag_propagation_configurations: NotRequired[list[TagPropagationConfigurationDict]]
