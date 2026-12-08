from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_segment_subscription_error import (
    DeleteSegmentSubscriptionErrorBody,
    delete_segment_subscription_error_mapper,
)
from ..errors.get_segment_subscription_error import (
    GetSegmentSubscriptionErrorBody,
    get_segment_subscription_error_mapper,
)
from ..errors.put_segment_subscription_error import (
    PutSegmentSubscriptionErrorBody,
    put_segment_subscription_error_mapper,
)
from ..models.delete_segment_subscription_response import DeleteSegmentSubscriptionResponse
from ..models.domains_segment_definitions_subscriptions_request import (
    DomainsSegmentDefinitionsSubscriptionsRequest,
    DomainsSegmentDefinitionsSubscriptionsRequestDict,
)
from ..models.get_segment_subscription_response import GetSegmentSubscriptionResponse
from ..models.put_segment_subscription_response import PutSegmentSubscriptionResponse
from ..server.server import Server


class Subscriptions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SubscriptionsWithRawResponse(client, server, auth)

    def delete_segment_subscription(
        self, domain_name: str, segment_definition_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteSegmentSubscriptionResponse:
        """Deletes a segment subscription for membership events. All active event notifications for this segment are
        stopped.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_segment_subscription(
                domain_name, segment_definition_name, request_options=request_options
            ),
        )

    def get_segment_subscription(
        self, domain_name: str, segment_definition_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSegmentSubscriptionResponse:
        """Returns the current subscription configuration, execution schedule, and status for segment membership events.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_segment_subscription(
                domain_name, segment_definition_name, request_options=request_options
            ),
        )

    def put_segment_subscription(
        self,
        domain_name: str,
        segment_definition_name: str,
        *,
        body: (
            DomainsSegmentDefinitionsSubscriptionsRequest | DomainsSegmentDefinitionsSubscriptionsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutSegmentSubscriptionResponse:
        """Creates or updates a segment subscription for membership events. When a subscription is created, an initial
        snapshot is taken and the system begins monitoring for membership changes. You can optionally set a schedule
        configuration interval to control how often membership snapshots are run. The interval can be from 1 to 24
        hours. If not set, the interval defaults to 24 hours. Scheduled snapshots run on a best-effort basis. If a
        scheduled snapshot takes longer than the configured interval, the next scheduled run does not start until the
        in-progress snapshot completes, so a run might be delayed or skipped and is not guaranteed to occur at exactly
        the requested time. For Classic segments, membership events are generated from these scheduled snapshots and
        also in near real-time as profile attribute changes occur. For SQL segments, membership events are generated
        only from the scheduled snapshots.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.put_segment_subscription(
                domain_name, segment_definition_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> SubscriptionsWithRawResponse:
        return self._with_raw_response


class AsyncSubscriptions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSubscriptionsWithRawResponse(client, server, auth)

    async def delete_segment_subscription(
        self,
        domain_name: str,
        segment_definition_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteSegmentSubscriptionResponse:
        """Deletes a segment subscription for membership events. All active event notifications for this segment are
        stopped.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_segment_subscription(
                domain_name, segment_definition_name, request_options=request_options
            ),
        )

    async def get_segment_subscription(
        self,
        domain_name: str,
        segment_definition_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetSegmentSubscriptionResponse:
        """Returns the current subscription configuration, execution schedule, and status for segment membership events.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_segment_subscription(
                domain_name, segment_definition_name, request_options=request_options
            ),
        )

    async def put_segment_subscription(
        self,
        domain_name: str,
        segment_definition_name: str,
        *,
        body: (
            DomainsSegmentDefinitionsSubscriptionsRequest | DomainsSegmentDefinitionsSubscriptionsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutSegmentSubscriptionResponse:
        """Creates or updates a segment subscription for membership events. When a subscription is created, an initial
        snapshot is taken and the system begins monitoring for membership changes. You can optionally set a schedule
        configuration interval to control how often membership snapshots are run. The interval can be from 1 to 24
        hours. If not set, the interval defaults to 24 hours. Scheduled snapshots run on a best-effort basis. If a
        scheduled snapshot takes longer than the configured interval, the next scheduled run does not start until the
        in-progress snapshot completes, so a run might be delayed or skipped and is not guaranteed to occur at exactly
        the requested time. For Classic segments, membership events are generated from these scheduled snapshots and
        also in near real-time as profile attribute changes occur. For SQL segments, membership events are generated
        only from the scheduled snapshots.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_segment_subscription(
                domain_name, segment_definition_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSubscriptionsWithRawResponse:
        return self._with_raw_response


class SubscriptionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_segment_subscription(
        self, domain_name: str, segment_definition_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteSegmentSubscriptionResponse, DeleteSegmentSubscriptionErrorBody]:
        """Deletes a segment subscription for membership events. All active event notifications for this segment are
        stopped.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary(
                "/domains/{DomainName}/segment-definitions/{SegmentDefinitionName}/subscriptions"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("SegmentDefinitionName", segment_definition_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteSegmentSubscriptionResponse],
            error_mapper=delete_segment_subscription_error_mapper,
            request_options=request_options,
        )

    def get_segment_subscription(
        self, domain_name: str, segment_definition_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSegmentSubscriptionResponse, GetSegmentSubscriptionErrorBody]:
        """Returns the current subscription configuration, execution schedule, and status for segment membership events.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary(
                "/domains/{DomainName}/segment-definitions/{SegmentDefinitionName}/subscriptions"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("SegmentDefinitionName", segment_definition_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSegmentSubscriptionResponse],
            error_mapper=get_segment_subscription_error_mapper,
            request_options=request_options,
        )

    def put_segment_subscription(
        self,
        domain_name: str,
        segment_definition_name: str,
        *,
        body: (
            DomainsSegmentDefinitionsSubscriptionsRequest | DomainsSegmentDefinitionsSubscriptionsRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutSegmentSubscriptionResponse, PutSegmentSubscriptionErrorBody]:
        """Creates or updates a segment subscription for membership events. When a subscription is created, an initial
        snapshot is taken and the system begins monitoring for membership changes. You can optionally set a schedule
        configuration interval to control how often membership snapshots are run. The interval can be from 1 to 24
        hours. If not set, the interval defaults to 24 hours. Scheduled snapshots run on a best-effort basis. If a
        scheduled snapshot takes longer than the configured interval, the next scheduled run does not start until the
        in-progress snapshot completes, so a run might be delayed or skipped and is not guaranteed to occur at exactly
        the requested time. For Classic segments, membership events are generated from these scheduled snapshots and
        also in near real-time as profile attribute changes occur. For SQL segments, membership events are generated
        only from the scheduled snapshots.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary(
                "/domains/{DomainName}/segment-definitions/{SegmentDefinitionName}/subscriptions"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("SegmentDefinitionName", segment_definition_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DomainsSegmentDefinitionsSubscriptionsRequest | DomainsSegmentDefinitionsSubscriptionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutSegmentSubscriptionResponse],
            error_mapper=put_segment_subscription_error_mapper,
            request_options=request_options,
        )


class AsyncSubscriptionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_segment_subscription(
        self,
        domain_name: str,
        segment_definition_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteSegmentSubscriptionResponse, DeleteSegmentSubscriptionErrorBody]:
        """Deletes a segment subscription for membership events. All active event notifications for this segment are
        stopped.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary(
                "/domains/{DomainName}/segment-definitions/{SegmentDefinitionName}/subscriptions"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("SegmentDefinitionName", segment_definition_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteSegmentSubscriptionResponse],
            error_mapper=delete_segment_subscription_error_mapper,
            request_options=request_options,
        )

    async def get_segment_subscription(
        self,
        domain_name: str,
        segment_definition_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSegmentSubscriptionResponse, GetSegmentSubscriptionErrorBody]:
        """Returns the current subscription configuration, execution schedule, and status for segment membership events.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary(
                "/domains/{DomainName}/segment-definitions/{SegmentDefinitionName}/subscriptions"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("SegmentDefinitionName", segment_definition_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSegmentSubscriptionResponse],
            error_mapper=get_segment_subscription_error_mapper,
            request_options=request_options,
        )

    async def put_segment_subscription(
        self,
        domain_name: str,
        segment_definition_name: str,
        *,
        body: (
            DomainsSegmentDefinitionsSubscriptionsRequest | DomainsSegmentDefinitionsSubscriptionsRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutSegmentSubscriptionResponse, PutSegmentSubscriptionErrorBody]:
        """Creates or updates a segment subscription for membership events. When a subscription is created, an initial
        snapshot is taken and the system begins monitoring for membership changes. You can optionally set a schedule
        configuration interval to control how often membership snapshots are run. The interval can be from 1 to 24
        hours. If not set, the interval defaults to 24 hours. Scheduled snapshots run on a best-effort basis. If a
        scheduled snapshot takes longer than the configured interval, the next scheduled run does not start until the
        in-progress snapshot completes, so a run might be delayed or skipped and is not guaranteed to occur at exactly
        the requested time. For Classic segments, membership events are generated from these scheduled snapshots and
        also in near real-time as profile attribute changes occur. For SQL segments, membership events are generated
        only from the scheduled snapshots.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary(
                "/domains/{DomainName}/segment-definitions/{SegmentDefinitionName}/subscriptions"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("SegmentDefinitionName", segment_definition_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DomainsSegmentDefinitionsSubscriptionsRequest | DomainsSegmentDefinitionsSubscriptionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutSegmentSubscriptionResponse],
            error_mapper=put_segment_subscription_error_mapper,
            request_options=request_options,
        )
