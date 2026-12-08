from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonConnectServiceSubscriptionsApi(str, Enum):
    """The current lifecycle status of the subscription. The following are valid values: STARTING: Initial snapshot is
    in progress. RUNNING: Notifications are active and running. STOPPED: Notifications have been stopped. FAILED:
    Notifications failed (for example, the Amazon Kinesis data stream became inaccessible)."""

    STARTING = "STARTING"
    RUNNING = "RUNNING"
    STOPPED = "STOPPED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonConnectServiceSubscriptionsApiOrStr: TypeAlias = Annotated[
    StatusAmazonConnectServiceSubscriptionsApi | str, open_enum_validator(StatusAmazonConnectServiceSubscriptionsApi)
]
