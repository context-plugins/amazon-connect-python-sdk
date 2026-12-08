from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServiceDomainApi(str, Enum):
    """PENDING The first status after configuration a rule-based matching rule. If it is an existing domain, the
    rule-based Identity Resolution waits one hour before creating the matching rule. If it is a new domain, the system
    will skip the PENDING stage. IN_PROGRESS The system is creating the rule-based matching rule. Under this status, the
    system is evaluating the existing data and you can no longer change the Rule-based matching configuration. ACTIVE
    The rule is ready to use. You can change the rule a day after the status is in ACTIVE."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


StatusAmazonConnectServiceDomainApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServiceDomainApi | str, open_enum_validator(StatusAmazonConnectServiceDomainApi)
]
