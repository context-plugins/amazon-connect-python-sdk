from __future__ import annotations

from typing import Any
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
from ..errors.create_event_integration_error import (
    CreateEventIntegrationErrorBody,
    create_event_integration_error_mapper,
)
from ..errors.delete_event_integration_error import (
    DeleteEventIntegrationErrorBody,
    delete_event_integration_error_mapper,
)
from ..errors.get_event_integration_error import GetEventIntegrationErrorBody, get_event_integration_error_mapper
from ..errors.list_event_integrations_error import ListEventIntegrationsErrorBody, list_event_integrations_error_mapper
from ..errors.update_event_integration_error import (
    UpdateEventIntegrationErrorBody,
    update_event_integration_error_mapper,
)
from ..models.create_event_integration_response import CreateEventIntegrationResponse
from ..models.event_integrations_request import EventIntegrationsRequest, EventIntegrationsRequestDict
from ..models.event_integrations_request_update_event_integration import (
    EventIntegrationsRequestUpdateEventIntegration,
    EventIntegrationsRequestUpdateEventIntegrationDict,
)
from ..models.get_event_integration_response import GetEventIntegrationResponse
from ..models.list_event_integrations_response import ListEventIntegrationsResponse
from ..server.server import Server


class Eventintegrations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EventintegrationsWithRawResponse(client, server, auth)

    def create_event_integration(
        self,
        *,
        body: EventIntegrationsRequest | EventIntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateEventIntegrationResponse:
        """Creates an EventIntegration, given a specified name, description, and a reference to an Amazon EventBridge
        bus in your account and a partner event source that pushes events to that bus. No objects are created in the
        your account, only metadata that is persisted on the EventIntegration control plane.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceError InvalidRequestException
                ResourceQuotaExceededException; ThrottlingException ``error`` is
                ``AppIntegrationsInvalidRequestException | AccessDeniedException | DuplicateResourceException |
                ResourceQuotaExceededException | InternalServiceError | RawError``."""
        return unwrap(self._with_raw_response.create_event_integration(body=body, request_options=request_options))

    def delete_event_integration(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified existing event integration. If the event integration is associated with clients, the
        request is rejected.

        Args:
            name: The name of the event integration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(self._with_raw_response.delete_event_integration(name, request_options=request_options))

    def get_event_integration(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetEventIntegrationResponse:
        """Returns information about the event integration.

        Args:
            name: The name of the event integration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(self._with_raw_response.get_event_integration(name, request_options=request_options))

    def list_event_integrations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEventIntegrationsResponse:
        """Returns a paginated list of event integrations in the account.

        Args:
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ThrottlingException ``error``
                is ``AppIntegrationsInvalidRequestException | AccessDeniedException | ThrottlingException |
                InternalServiceError | RawError``."""
        return unwrap(
            self._with_raw_response.list_event_integrations(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_event_integration(
        self,
        name: str,
        *,
        body: (
            EventIntegrationsRequestUpdateEventIntegration | EventIntegrationsRequestUpdateEventIntegrationDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the description of an event integration.

        Args:
            name: The name of the event integration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(
            self._with_raw_response.update_event_integration(name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> EventintegrationsWithRawResponse:
        return self._with_raw_response


class AsyncEventintegrations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEventintegrationsWithRawResponse(client, server, auth)

    async def create_event_integration(
        self,
        *,
        body: EventIntegrationsRequest | EventIntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateEventIntegrationResponse:
        """Creates an EventIntegration, given a specified name, description, and a reference to an Amazon EventBridge
        bus in your account and a partner event source that pushes events to that bus. No objects are created in the
        your account, only metadata that is persisted on the EventIntegration control plane.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceError InvalidRequestException
                ResourceQuotaExceededException; ThrottlingException ``error`` is
                ``AppIntegrationsInvalidRequestException | AccessDeniedException | DuplicateResourceException |
                ResourceQuotaExceededException | InternalServiceError | RawError``."""
        return unwrap(
            await self._with_raw_response.create_event_integration(body=body, request_options=request_options)
        )

    async def delete_event_integration(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified existing event integration. If the event integration is associated with clients, the
        request is rejected.

        Args:
            name: The name of the event integration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(await self._with_raw_response.delete_event_integration(name, request_options=request_options))

    async def get_event_integration(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetEventIntegrationResponse:
        """Returns information about the event integration.

        Args:
            name: The name of the event integration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(await self._with_raw_response.get_event_integration(name, request_options=request_options))

    async def list_event_integrations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEventIntegrationsResponse:
        """Returns a paginated list of event integrations in the account.

        Args:
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ThrottlingException ``error``
                is ``AppIntegrationsInvalidRequestException | AccessDeniedException | ThrottlingException |
                InternalServiceError | RawError``."""
        return unwrap(
            await self._with_raw_response.list_event_integrations(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_event_integration(
        self,
        name: str,
        *,
        body: (
            EventIntegrationsRequestUpdateEventIntegration | EventIntegrationsRequestUpdateEventIntegrationDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the description of an event integration.

        Args:
            name: The name of the event integration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(
            await self._with_raw_response.update_event_integration(name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncEventintegrationsWithRawResponse:
        return self._with_raw_response


class EventintegrationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_event_integration(
        self,
        *,
        body: EventIntegrationsRequest | EventIntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEventIntegrationResponse, CreateEventIntegrationErrorBody]:
        """Creates an EventIntegration, given a specified name, description, and a reference to an Amazon EventBridge
        bus in your account and a partner event source that pushes events to that bus. No objects are created in the
        your account, only metadata that is persisted on the EventIntegration control plane.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_applications_api("/eventIntegrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventIntegrationsRequest | EventIntegrationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateEventIntegrationResponse],
            error_mapper=create_event_integration_error_mapper,
            request_options=request_options,
        )

    def delete_event_integration(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteEventIntegrationErrorBody]:
        """Deletes the specified existing event integration. If the event integration is associated with clients, the
        request is rejected.

        Args:
            name: The name of the event integration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_applications_api("/eventIntegrations/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_event_integration_error_mapper,
            request_options=request_options,
        )

    def get_event_integration(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetEventIntegrationResponse, GetEventIntegrationErrorBody]:
        """Returns information about the event integration.

        Args:
            name: The name of the event integration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api("/eventIntegrations/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEventIntegrationResponse],
            error_mapper=get_event_integration_error_mapper,
            request_options=request_options,
        )

    def list_event_integrations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEventIntegrationsResponse, ListEventIntegrationsErrorBody]:
        """Returns a paginated list of event integrations in the account.

        Args:
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api("/eventIntegrations"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEventIntegrationsResponse],
            error_mapper=list_event_integrations_error_mapper,
            request_options=request_options,
        )

    def update_event_integration(
        self,
        name: str,
        *,
        body: (
            EventIntegrationsRequestUpdateEventIntegration | EventIntegrationsRequestUpdateEventIntegrationDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateEventIntegrationErrorBody]:
        """Updates the description of an event integration.

        Args:
            name: The name of the event integration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_connect_service_applications_api("/eventIntegrations/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    EventIntegrationsRequestUpdateEventIntegration
                    | EventIntegrationsRequestUpdateEventIntegrationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_event_integration_error_mapper,
            request_options=request_options,
        )


class AsyncEventintegrationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_event_integration(
        self,
        *,
        body: EventIntegrationsRequest | EventIntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEventIntegrationResponse, CreateEventIntegrationErrorBody]:
        """Creates an EventIntegration, given a specified name, description, and a reference to an Amazon EventBridge
        bus in your account and a partner event source that pushes events to that bus. No objects are created in the
        your account, only metadata that is persisted on the EventIntegration control plane.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_applications_api("/eventIntegrations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventIntegrationsRequest | EventIntegrationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateEventIntegrationResponse],
            error_mapper=create_event_integration_error_mapper,
            request_options=request_options,
        )

    async def delete_event_integration(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteEventIntegrationErrorBody]:
        """Deletes the specified existing event integration. If the event integration is associated with clients, the
        request is rejected.

        Args:
            name: The name of the event integration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_applications_api("/eventIntegrations/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_event_integration_error_mapper,
            request_options=request_options,
        )

    async def get_event_integration(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetEventIntegrationResponse, GetEventIntegrationErrorBody]:
        """Returns information about the event integration.

        Args:
            name: The name of the event integration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api("/eventIntegrations/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEventIntegrationResponse],
            error_mapper=get_event_integration_error_mapper,
            request_options=request_options,
        )

    async def list_event_integrations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEventIntegrationsResponse, ListEventIntegrationsErrorBody]:
        """Returns a paginated list of event integrations in the account.

        Args:
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api("/eventIntegrations"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEventIntegrationsResponse],
            error_mapper=list_event_integrations_error_mapper,
            request_options=request_options,
        )

    async def update_event_integration(
        self,
        name: str,
        *,
        body: (
            EventIntegrationsRequestUpdateEventIntegration | EventIntegrationsRequestUpdateEventIntegrationDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateEventIntegrationErrorBody]:
        """Updates the description of an event integration.

        Args:
            name: The name of the event integration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_connect_service_applications_api("/eventIntegrations/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    EventIntegrationsRequestUpdateEventIntegration
                    | EventIntegrationsRequestUpdateEventIntegrationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_event_integration_error_mapper,
            request_options=request_options,
        )
