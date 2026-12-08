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
from ..errors.create_hours_of_operation_override_error import (
    CreateHoursOfOperationOverrideErrorBody,
    create_hours_of_operation_override_error_mapper,
)
from ..errors.delete_hours_of_operation_override_error import (
    DeleteHoursOfOperationOverrideErrorBody,
    delete_hours_of_operation_override_error_mapper,
)
from ..errors.describe_hours_of_operation_override_error import (
    DescribeHoursOfOperationOverrideErrorBody,
    describe_hours_of_operation_override_error_mapper,
)
from ..errors.list_hours_of_operation_overrides_error import (
    ListHoursOfOperationOverridesErrorBody,
    list_hours_of_operation_overrides_error_mapper,
)
from ..errors.update_hours_of_operation_override_error import (
    UpdateHoursOfOperationOverrideErrorBody,
    update_hours_of_operation_override_error_mapper,
)
from ..models.create_hours_of_operation_override_response import CreateHoursOfOperationOverrideResponse
from ..models.describe_hours_of_operation_override_response import DescribeHoursOfOperationOverrideResponse
from ..models.hours_of_operations_overrides_hours_of_operation_override_id_request import (
    HoursOfOperationsOverridesHoursOfOperationOverrideIdRequest,
    HoursOfOperationsOverridesHoursOfOperationOverrideIdRequestDict,
)
from ..models.hours_of_operations_overrides_request import (
    HoursOfOperationsOverridesRequest,
    HoursOfOperationsOverridesRequestDict,
)
from ..models.list_hours_of_operation_overrides_response import ListHoursOfOperationOverridesResponse
from ..server.server import Server


class Overrides:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OverridesWithRawResponse(client, server, auth)

    def create_hours_of_operation_override(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        *,
        body: HoursOfOperationsOverridesRequest | HoursOfOperationsOverridesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateHoursOfOperationOverrideResponse:
        """Creates an hours of operation override in an Connect Customer hours of operation resource.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException LimitExceededException; ThrottlingException ResourceNotFoundException ``error``
                is ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_hours_of_operation_override(
                instance_id, hours_of_operation_id, body=body, request_options=request_options
            ),
        )

    def delete_hours_of_operation_override(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        hours_of_operation_override_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes an hours of operation override in an Connect Customer hours of operation resource.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation.
            hours_of_operation_override_id: The identifier for the hours of operation override.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_hours_of_operation_override(
                instance_id, hours_of_operation_id, hours_of_operation_override_id, request_options=request_options
            ),
        )

    def describe_hours_of_operation_override(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        hours_of_operation_override_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeHoursOfOperationOverrideResponse:
        """Describes the hours of operation override.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation.
            hours_of_operation_override_id: The identifier for the hours of operation override.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_hours_of_operation_override(
                instance_id, hours_of_operation_id, hours_of_operation_override_id, request_options=request_options
            ),
        )

    def list_hours_of_operation_overrides(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListHoursOfOperationOverridesResponse:
        """List the hours of operation overrides.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_hours_of_operation_overrides(
                instance_id,
                hours_of_operation_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_hours_of_operation_override(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        hours_of_operation_override_id: str,
        *,
        body: (
            HoursOfOperationsOverridesHoursOfOperationOverrideIdRequest
            | HoursOfOperationsOverridesHoursOfOperationOverrideIdRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Update the hours of operation override.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation.
            hours_of_operation_override_id: The identifier for the hours of operation override.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConditionalOperationFailedException; DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | ResourceNotFoundException |
                ConditionalOperationFailedException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_hours_of_operation_override(
                instance_id,
                hours_of_operation_id,
                hours_of_operation_override_id,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> OverridesWithRawResponse:
        return self._with_raw_response


class AsyncOverrides:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOverridesWithRawResponse(client, server, auth)

    async def create_hours_of_operation_override(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        *,
        body: HoursOfOperationsOverridesRequest | HoursOfOperationsOverridesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateHoursOfOperationOverrideResponse:
        """Creates an hours of operation override in an Connect Customer hours of operation resource.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException LimitExceededException; ThrottlingException ResourceNotFoundException ``error``
                is ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_hours_of_operation_override(
                instance_id, hours_of_operation_id, body=body, request_options=request_options
            ),
        )

    async def delete_hours_of_operation_override(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        hours_of_operation_override_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes an hours of operation override in an Connect Customer hours of operation resource.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation.
            hours_of_operation_override_id: The identifier for the hours of operation override.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_hours_of_operation_override(
                instance_id, hours_of_operation_id, hours_of_operation_override_id, request_options=request_options
            ),
        )

    async def describe_hours_of_operation_override(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        hours_of_operation_override_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeHoursOfOperationOverrideResponse:
        """Describes the hours of operation override.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation.
            hours_of_operation_override_id: The identifier for the hours of operation override.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_hours_of_operation_override(
                instance_id, hours_of_operation_id, hours_of_operation_override_id, request_options=request_options
            ),
        )

    async def list_hours_of_operation_overrides(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListHoursOfOperationOverridesResponse:
        """List the hours of operation overrides.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_hours_of_operation_overrides(
                instance_id,
                hours_of_operation_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_hours_of_operation_override(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        hours_of_operation_override_id: str,
        *,
        body: (
            HoursOfOperationsOverridesHoursOfOperationOverrideIdRequest
            | HoursOfOperationsOverridesHoursOfOperationOverrideIdRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Update the hours of operation override.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation.
            hours_of_operation_override_id: The identifier for the hours of operation override.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConditionalOperationFailedException; DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | ResourceNotFoundException |
                ConditionalOperationFailedException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_hours_of_operation_override(
                instance_id,
                hours_of_operation_id,
                hours_of_operation_override_id,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOverridesWithRawResponse:
        return self._with_raw_response


class OverridesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_hours_of_operation_override(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        *,
        body: HoursOfOperationsOverridesRequest | HoursOfOperationsOverridesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateHoursOfOperationOverrideResponse, CreateHoursOfOperationOverrideErrorBody]:
        """Creates an hours of operation override in an Connect Customer hours of operation resource.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/hours-of-operations/{InstanceId}/{HoursOfOperationId}/overrides"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("HoursOfOperationId", hours_of_operation_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[HoursOfOperationsOverridesRequest | HoursOfOperationsOverridesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateHoursOfOperationOverrideResponse],
            error_mapper=create_hours_of_operation_override_error_mapper,
            request_options=request_options,
        )

    def delete_hours_of_operation_override(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        hours_of_operation_override_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteHoursOfOperationOverrideErrorBody]:
        """Deletes an hours of operation override in an Connect Customer hours of operation resource.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation.
            hours_of_operation_override_id: The identifier for the hours of operation override.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/hours-of-operations/{InstanceId}/{HoursOfOperationId}/overrides/{HoursOfOperationOverrideId}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("HoursOfOperationId", hours_of_operation_id),
                param[str]("HoursOfOperationOverrideId", hours_of_operation_override_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_hours_of_operation_override_error_mapper,
            request_options=request_options,
        )

    def describe_hours_of_operation_override(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        hours_of_operation_override_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeHoursOfOperationOverrideResponse, DescribeHoursOfOperationOverrideErrorBody]:
        """Describes the hours of operation override.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation.
            hours_of_operation_override_id: The identifier for the hours of operation override.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/hours-of-operations/{InstanceId}/{HoursOfOperationId}/overrides/{HoursOfOperationOverrideId}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("HoursOfOperationId", hours_of_operation_id),
                param[str]("HoursOfOperationOverrideId", hours_of_operation_override_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeHoursOfOperationOverrideResponse],
            error_mapper=describe_hours_of_operation_override_error_mapper,
            request_options=request_options,
        )

    def list_hours_of_operation_overrides(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListHoursOfOperationOverridesResponse, ListHoursOfOperationOverridesErrorBody]:
        """List the hours of operation overrides.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/hours-of-operations/{InstanceId}/{HoursOfOperationId}/overrides"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("HoursOfOperationId", hours_of_operation_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListHoursOfOperationOverridesResponse],
            error_mapper=list_hours_of_operation_overrides_error_mapper,
            request_options=request_options,
        )

    def update_hours_of_operation_override(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        hours_of_operation_override_id: str,
        *,
        body: (
            HoursOfOperationsOverridesHoursOfOperationOverrideIdRequest
            | HoursOfOperationsOverridesHoursOfOperationOverrideIdRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateHoursOfOperationOverrideErrorBody]:
        """Update the hours of operation override.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation.
            hours_of_operation_override_id: The identifier for the hours of operation override.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/hours-of-operations/{InstanceId}/{HoursOfOperationId}/overrides/{HoursOfOperationOverrideId}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("HoursOfOperationId", hours_of_operation_id),
                param[str]("HoursOfOperationOverrideId", hours_of_operation_override_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    HoursOfOperationsOverridesHoursOfOperationOverrideIdRequest
                    | HoursOfOperationsOverridesHoursOfOperationOverrideIdRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_hours_of_operation_override_error_mapper,
            request_options=request_options,
        )


class AsyncOverridesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_hours_of_operation_override(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        *,
        body: HoursOfOperationsOverridesRequest | HoursOfOperationsOverridesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateHoursOfOperationOverrideResponse, CreateHoursOfOperationOverrideErrorBody]:
        """Creates an hours of operation override in an Connect Customer hours of operation resource.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/hours-of-operations/{InstanceId}/{HoursOfOperationId}/overrides"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("HoursOfOperationId", hours_of_operation_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[HoursOfOperationsOverridesRequest | HoursOfOperationsOverridesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateHoursOfOperationOverrideResponse],
            error_mapper=create_hours_of_operation_override_error_mapper,
            request_options=request_options,
        )

    async def delete_hours_of_operation_override(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        hours_of_operation_override_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteHoursOfOperationOverrideErrorBody]:
        """Deletes an hours of operation override in an Connect Customer hours of operation resource.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation.
            hours_of_operation_override_id: The identifier for the hours of operation override.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/hours-of-operations/{InstanceId}/{HoursOfOperationId}/overrides/{HoursOfOperationOverrideId}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("HoursOfOperationId", hours_of_operation_id),
                param[str]("HoursOfOperationOverrideId", hours_of_operation_override_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_hours_of_operation_override_error_mapper,
            request_options=request_options,
        )

    async def describe_hours_of_operation_override(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        hours_of_operation_override_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeHoursOfOperationOverrideResponse, DescribeHoursOfOperationOverrideErrorBody]:
        """Describes the hours of operation override.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation.
            hours_of_operation_override_id: The identifier for the hours of operation override.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/hours-of-operations/{InstanceId}/{HoursOfOperationId}/overrides/{HoursOfOperationOverrideId}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("HoursOfOperationId", hours_of_operation_id),
                param[str]("HoursOfOperationOverrideId", hours_of_operation_override_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeHoursOfOperationOverrideResponse],
            error_mapper=describe_hours_of_operation_override_error_mapper,
            request_options=request_options,
        )

    async def list_hours_of_operation_overrides(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListHoursOfOperationOverridesResponse, ListHoursOfOperationOverridesErrorBody]:
        """List the hours of operation overrides.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/hours-of-operations/{InstanceId}/{HoursOfOperationId}/overrides"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("HoursOfOperationId", hours_of_operation_id),
            ],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListHoursOfOperationOverridesResponse],
            error_mapper=list_hours_of_operation_overrides_error_mapper,
            request_options=request_options,
        )

    async def update_hours_of_operation_override(
        self,
        instance_id: str,
        hours_of_operation_id: str,
        hours_of_operation_override_id: str,
        *,
        body: (
            HoursOfOperationsOverridesHoursOfOperationOverrideIdRequest
            | HoursOfOperationsOverridesHoursOfOperationOverrideIdRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateHoursOfOperationOverrideErrorBody]:
        """Update the hours of operation override.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            hours_of_operation_id: The identifier for the hours of operation.
            hours_of_operation_override_id: The identifier for the hours of operation override.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/hours-of-operations/{InstanceId}/{HoursOfOperationId}/overrides/{HoursOfOperationOverrideId}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("HoursOfOperationId", hours_of_operation_id),
                param[str]("HoursOfOperationOverrideId", hours_of_operation_override_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    HoursOfOperationsOverridesHoursOfOperationOverrideIdRequest
                    | HoursOfOperationsOverridesHoursOfOperationOverrideIdRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_hours_of_operation_override_error_mapper,
            request_options=request_options,
        )
