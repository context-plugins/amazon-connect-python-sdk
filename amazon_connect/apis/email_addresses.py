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
from ..errors.create_email_address_error import CreateEmailAddressErrorBody, create_email_address_error_mapper
from ..errors.delete_email_address_error import DeleteEmailAddressErrorBody, delete_email_address_error_mapper
from ..errors.describe_email_address_error import DescribeEmailAddressErrorBody, describe_email_address_error_mapper
from ..errors.list_queue_email_addresses_error import (
    ListQueueEmailAddressesErrorBody,
    list_queue_email_addresses_error_mapper,
)
from ..errors.update_email_address_metadata_error import (
    UpdateEmailAddressMetadataErrorBody,
    update_email_address_metadata_error_mapper,
)
from ..models.create_email_address_response import CreateEmailAddressResponse
from ..models.describe_email_address_response import DescribeEmailAddressResponse
from ..models.email_addresses_request import EmailAddressesRequest, EmailAddressesRequestDict
from ..models.email_addresses_request_update_email_address_metadata import (
    EmailAddressesRequestUpdateEmailAddressMetadata,
    EmailAddressesRequestUpdateEmailAddressMetadataDict,
)
from ..models.list_queue_email_addresses_response import ListQueueEmailAddressesResponse
from ..models.update_email_address_metadata_response import UpdateEmailAddressMetadataResponse
from ..server.server import Server


class EmailAddresses:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EmailAddressesWithRawResponse(client, server, auth)

    def create_email_address(
        self,
        instance_id: str,
        *,
        body: EmailAddressesRequest | EmailAddressesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateEmailAddressResponse:
        """Create new email address in the specified Connect Customer instance. For more information about email
        addresses, see Create email addresses in the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException; IdempotencyException; ResourceConflictException
                InternalServiceException InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``InvalidParameterException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_email_address(instance_id, body=body, request_options=request_options)
        )

    def delete_email_address(
        self, instance_id: str, email_address_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes email address from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            email_address_id: The identifier of the email address.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceConflictException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                ResourceConflictException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_email_address(instance_id, email_address_id, request_options=request_options)
        )

    def describe_email_address(
        self, instance_id: str, email_address_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeEmailAddressResponse:
        """Describe email address form the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            email_address_id: The identifier of the email address.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_email_address(
                instance_id, email_address_id, request_options=request_options
            ),
        )

    def list_queue_email_addresses(
        self,
        instance_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListQueueEmailAddressesResponse:
        """Lists all email addresses that are currently associated with a specific queue, providing details about which
        "From" email addresses agents can select when handling email contacts. This helps administrators manage agent
        email address options and understand the available choices for different brands and business units. Important
        things to know The response includes metadata about each email address available for agent selection, including
        whether it's configured as the default outbound email. Agents can select from these email addresses when
        replying to inbound contacts or initiating outbound contacts in this queue. The list includes both explicitly
        associated email addresses and any default outbound email address configured for the queue. Results are
        paginated to handle queues with many associated email addresses (up to 50 per queue).

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_queue_email_addresses(
                instance_id, queue_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_email_address_metadata(
        self,
        instance_id: str,
        email_address_id: str,
        *,
        body: (
            EmailAddressesRequestUpdateEmailAddressMetadata | EmailAddressesRequestUpdateEmailAddressMetadataDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateEmailAddressMetadataResponse:
        """Updates an email address metadata. For more information about email addresses, see Create email addresses in
        the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            email_address_id: The identifier of the email address.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | IdempotencyException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_email_address_metadata(
                instance_id, email_address_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> EmailAddressesWithRawResponse:
        return self._with_raw_response


class AsyncEmailAddresses:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEmailAddressesWithRawResponse(client, server, auth)

    async def create_email_address(
        self,
        instance_id: str,
        *,
        body: EmailAddressesRequest | EmailAddressesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateEmailAddressResponse:
        """Create new email address in the specified Connect Customer instance. For more information about email
        addresses, see Create email addresses in the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException; IdempotencyException; ResourceConflictException
                InternalServiceException InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``InvalidParameterException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_email_address(instance_id, body=body, request_options=request_options)
        )

    async def delete_email_address(
        self, instance_id: str, email_address_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes email address from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            email_address_id: The identifier of the email address.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceConflictException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                ResourceConflictException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_email_address(
                instance_id, email_address_id, request_options=request_options
            ),
        )

    async def describe_email_address(
        self, instance_id: str, email_address_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeEmailAddressResponse:
        """Describe email address form the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            email_address_id: The identifier of the email address.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_email_address(
                instance_id, email_address_id, request_options=request_options
            ),
        )

    async def list_queue_email_addresses(
        self,
        instance_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListQueueEmailAddressesResponse:
        """Lists all email addresses that are currently associated with a specific queue, providing details about which
        "From" email addresses agents can select when handling email contacts. This helps administrators manage agent
        email address options and understand the available choices for different brands and business units. Important
        things to know The response includes metadata about each email address available for agent selection, including
        whether it's configured as the default outbound email. Agents can select from these email addresses when
        replying to inbound contacts or initiating outbound contacts in this queue. The list includes both explicitly
        associated email addresses and any default outbound email address configured for the queue. Results are
        paginated to handle queues with many associated email addresses (up to 50 per queue).

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_queue_email_addresses(
                instance_id, queue_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_email_address_metadata(
        self,
        instance_id: str,
        email_address_id: str,
        *,
        body: (
            EmailAddressesRequestUpdateEmailAddressMetadata | EmailAddressesRequestUpdateEmailAddressMetadataDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateEmailAddressMetadataResponse:
        """Updates an email address metadata. For more information about email addresses, see Create email addresses in
        the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            email_address_id: The identifier of the email address.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | IdempotencyException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_email_address_metadata(
                instance_id, email_address_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEmailAddressesWithRawResponse:
        return self._with_raw_response


class EmailAddressesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_email_address(
        self,
        instance_id: str,
        *,
        body: EmailAddressesRequest | EmailAddressesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEmailAddressResponse, CreateEmailAddressErrorBody]:
        """Create new email address in the specified Connect Customer instance. For more information about email
        addresses, see Create email addresses in the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/email-addresses/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EmailAddressesRequest | EmailAddressesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateEmailAddressResponse],
            error_mapper=create_email_address_error_mapper,
            request_options=request_options,
        )

    def delete_email_address(
        self, instance_id: str, email_address_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteEmailAddressErrorBody]:
        """Deletes email address from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            email_address_id: The identifier of the email address.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/email-addresses/{InstanceId}/{EmailAddressId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EmailAddressId", email_address_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_email_address_error_mapper,
            request_options=request_options,
        )

    def describe_email_address(
        self, instance_id: str, email_address_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeEmailAddressResponse, DescribeEmailAddressErrorBody]:
        """Describe email address form the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            email_address_id: The identifier of the email address.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/email-addresses/{InstanceId}/{EmailAddressId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EmailAddressId", email_address_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeEmailAddressResponse],
            error_mapper=describe_email_address_error_mapper,
            request_options=request_options,
        )

    def list_queue_email_addresses(
        self,
        instance_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueueEmailAddressesResponse, ListQueueEmailAddressesErrorBody]:
        """Lists all email addresses that are currently associated with a specific queue, providing details about which
        "From" email addresses agents can select when handling email contacts. This helps administrators manage agent
        email address options and understand the available choices for different brands and business units. Important
        things to know The response includes metadata about each email address available for agent selection, including
        whether it's configured as the default outbound email. Agents can select from these email addresses when
        replying to inbound contacts or initiating outbound contacts in this queue. The list includes both explicitly
        associated email addresses and any default outbound email address configured for the queue. Results are
        paginated to handle queues with many associated email addresses (up to 50 per queue).

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/queues/{InstanceId}/{QueueId}/email-addresses"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QueueId", queue_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListQueueEmailAddressesResponse],
            error_mapper=list_queue_email_addresses_error_mapper,
            request_options=request_options,
        )

    def update_email_address_metadata(
        self,
        instance_id: str,
        email_address_id: str,
        *,
        body: (
            EmailAddressesRequestUpdateEmailAddressMetadata | EmailAddressesRequestUpdateEmailAddressMetadataDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEmailAddressMetadataResponse, UpdateEmailAddressMetadataErrorBody]:
        """Updates an email address metadata. For more information about email addresses, see Create email addresses in
        the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            email_address_id: The identifier of the email address.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/email-addresses/{InstanceId}/{EmailAddressId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EmailAddressId", email_address_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    EmailAddressesRequestUpdateEmailAddressMetadata
                    | EmailAddressesRequestUpdateEmailAddressMetadataDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateEmailAddressMetadataResponse],
            error_mapper=update_email_address_metadata_error_mapper,
            request_options=request_options,
        )


class AsyncEmailAddressesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_email_address(
        self,
        instance_id: str,
        *,
        body: EmailAddressesRequest | EmailAddressesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEmailAddressResponse, CreateEmailAddressErrorBody]:
        """Create new email address in the specified Connect Customer instance. For more information about email
        addresses, see Create email addresses in the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/email-addresses/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EmailAddressesRequest | EmailAddressesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateEmailAddressResponse],
            error_mapper=create_email_address_error_mapper,
            request_options=request_options,
        )

    async def delete_email_address(
        self, instance_id: str, email_address_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteEmailAddressErrorBody]:
        """Deletes email address from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            email_address_id: The identifier of the email address.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/email-addresses/{InstanceId}/{EmailAddressId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EmailAddressId", email_address_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_email_address_error_mapper,
            request_options=request_options,
        )

    async def describe_email_address(
        self, instance_id: str, email_address_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeEmailAddressResponse, DescribeEmailAddressErrorBody]:
        """Describe email address form the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            email_address_id: The identifier of the email address.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/email-addresses/{InstanceId}/{EmailAddressId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EmailAddressId", email_address_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeEmailAddressResponse],
            error_mapper=describe_email_address_error_mapper,
            request_options=request_options,
        )

    async def list_queue_email_addresses(
        self,
        instance_id: str,
        queue_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListQueueEmailAddressesResponse, ListQueueEmailAddressesErrorBody]:
        """Lists all email addresses that are currently associated with a specific queue, providing details about which
        "From" email addresses agents can select when handling email contacts. This helps administrators manage agent
        email address options and understand the available choices for different brands and business units. Important
        things to know The response includes metadata about each email address available for agent selection, including
        whether it's configured as the default outbound email. Agents can select from these email addresses when
        replying to inbound contacts or initiating outbound contacts in this queue. The list includes both explicitly
        associated email addresses and any default outbound email address configured for the queue. Results are
        paginated to handle queues with many associated email addresses (up to 50 per queue).

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            queue_id: The identifier for the queue.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/queues/{InstanceId}/{QueueId}/email-addresses"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("QueueId", queue_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListQueueEmailAddressesResponse],
            error_mapper=list_queue_email_addresses_error_mapper,
            request_options=request_options,
        )

    async def update_email_address_metadata(
        self,
        instance_id: str,
        email_address_id: str,
        *,
        body: (
            EmailAddressesRequestUpdateEmailAddressMetadata | EmailAddressesRequestUpdateEmailAddressMetadataDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEmailAddressMetadataResponse, UpdateEmailAddressMetadataErrorBody]:
        """Updates an email address metadata. For more information about email addresses, see Create email addresses in
        the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            email_address_id: The identifier of the email address.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/email-addresses/{InstanceId}/{EmailAddressId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("EmailAddressId", email_address_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    EmailAddressesRequestUpdateEmailAddressMetadata
                    | EmailAddressesRequestUpdateEmailAddressMetadataDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateEmailAddressMetadataResponse],
            error_mapper=update_email_address_metadata_error_mapper,
            request_options=request_options,
        )
