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
from ..errors.create_routing_profile_error import CreateRoutingProfileErrorBody, create_routing_profile_error_mapper
from ..errors.delete_routing_profile_error import DeleteRoutingProfileErrorBody, delete_routing_profile_error_mapper
from ..errors.describe_routing_profile_error import (
    DescribeRoutingProfileErrorBody,
    describe_routing_profile_error_mapper,
)
from ..errors.list_routing_profiles2_error import ListRoutingProfiles2ErrorBody, list_routing_profiles2_error_mapper
from ..errors.update_user_routing_profile_error import (
    UpdateUserRoutingProfileErrorBody,
    update_user_routing_profile_error_mapper,
)
from ..models.create_routing_profile_response import CreateRoutingProfileResponse
from ..models.describe_routing_profile_response import DescribeRoutingProfileResponse
from ..models.list_routing_profiles_response import ListRoutingProfilesResponse
from ..models.routing_profiles_request import RoutingProfilesRequest, RoutingProfilesRequestDict
from ..models.users_routing_profile_request import UsersRoutingProfileRequest, UsersRoutingProfileRequestDict
from ..server.server import Server


class RoutingProfiles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RoutingProfilesWithRawResponse(client, server, auth)

    def create_routing_profile(
        self,
        instance_id: str,
        *,
        body: RoutingProfilesRequest | RoutingProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRoutingProfileResponse:
        """Creates a new routing profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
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
            self._with_raw_response.create_routing_profile(instance_id, body=body, request_options=request_options)
        )

    def delete_routing_profile(
        self, instance_id: str, routing_profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a routing profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException ResourceInUseException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ResourceInUseException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_routing_profile(
                instance_id, routing_profile_id, request_options=request_options
            ),
        )

    def describe_routing_profile(
        self, instance_id: str, routing_profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeRoutingProfileResponse:
        """Describes the specified routing profile. DescribeRoutingProfile does not populate AssociatedQueueIds in its
        response. The example Response Syntax shown on this page is incorrect; we are working to update it.
        SearchRoutingProfiles does include AssociatedQueueIds.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_routing_profile(
                instance_id, routing_profile_id, request_options=request_options
            ),
        )

    def list_routing_profiles2(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRoutingProfilesResponse:
        """Provides summary information about the routing profiles for the specified Connect Customer instance. For more
        information about routing profiles, see Routing Profiles and Create a Routing Profile in the Connect Customer
        Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_routing_profiles2(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_user_routing_profile(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersRoutingProfileRequest | UsersRoutingProfileRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Assigns the specified routing profile to the specified user.

        Args:
            user_id: The identifier of the user account.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_user_routing_profile(
                user_id, instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RoutingProfilesWithRawResponse:
        return self._with_raw_response


class AsyncRoutingProfiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRoutingProfilesWithRawResponse(client, server, auth)

    async def create_routing_profile(
        self,
        instance_id: str,
        *,
        body: RoutingProfilesRequest | RoutingProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRoutingProfileResponse:
        """Creates a new routing profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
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
            await self._with_raw_response.create_routing_profile(
                instance_id, body=body, request_options=request_options
            ),
        )

    async def delete_routing_profile(
        self, instance_id: str, routing_profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a routing profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException ResourceInUseException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ResourceInUseException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_routing_profile(
                instance_id, routing_profile_id, request_options=request_options
            ),
        )

    async def describe_routing_profile(
        self, instance_id: str, routing_profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeRoutingProfileResponse:
        """Describes the specified routing profile. DescribeRoutingProfile does not populate AssociatedQueueIds in its
        response. The example Response Syntax shown on this page is incorrect; we are working to update it.
        SearchRoutingProfiles does include AssociatedQueueIds.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_routing_profile(
                instance_id, routing_profile_id, request_options=request_options
            ),
        )

    async def list_routing_profiles2(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRoutingProfilesResponse:
        """Provides summary information about the routing profiles for the specified Connect Customer instance. For more
        information about routing profiles, see Routing Profiles and Create a Routing Profile in the Connect Customer
        Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_routing_profiles2(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_user_routing_profile(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersRoutingProfileRequest | UsersRoutingProfileRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Assigns the specified routing profile to the specified user.

        Args:
            user_id: The identifier of the user account.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_user_routing_profile(
                user_id, instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRoutingProfilesWithRawResponse:
        return self._with_raw_response


class RoutingProfilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_routing_profile(
        self,
        instance_id: str,
        *,
        body: RoutingProfilesRequest | RoutingProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRoutingProfileResponse, CreateRoutingProfileErrorBody]:
        """Creates a new routing profile.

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
            url_template=self._server.default("/routing-profiles/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutingProfilesRequest | RoutingProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRoutingProfileResponse],
            error_mapper=create_routing_profile_error_mapper,
            request_options=request_options,
        )

    def delete_routing_profile(
        self, instance_id: str, routing_profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRoutingProfileErrorBody]:
        """Deletes a routing profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/routing-profiles/{InstanceId}/{RoutingProfileId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("RoutingProfileId", routing_profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_routing_profile_error_mapper,
            request_options=request_options,
        )

    def describe_routing_profile(
        self, instance_id: str, routing_profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeRoutingProfileResponse, DescribeRoutingProfileErrorBody]:
        """Describes the specified routing profile. DescribeRoutingProfile does not populate AssociatedQueueIds in its
        response. The example Response Syntax shown on this page is incorrect; we are working to update it.
        SearchRoutingProfiles does include AssociatedQueueIds.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/routing-profiles/{InstanceId}/{RoutingProfileId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("RoutingProfileId", routing_profile_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeRoutingProfileResponse],
            error_mapper=describe_routing_profile_error_mapper,
            request_options=request_options,
        )

    def list_routing_profiles2(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRoutingProfilesResponse, ListRoutingProfiles2ErrorBody]:
        """Provides summary information about the routing profiles for the specified Connect Customer instance. For more
        information about routing profiles, see Routing Profiles and Create a Routing Profile in the Connect Customer
        Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/routing-profiles-summary/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRoutingProfilesResponse],
            error_mapper=list_routing_profiles2_error_mapper,
            request_options=request_options,
        )

    def update_user_routing_profile(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersRoutingProfileRequest | UsersRoutingProfileRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateUserRoutingProfileErrorBody]:
        """Assigns the specified routing profile to the specified user.

        Args:
            user_id: The identifier of the user account.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/users/{InstanceId}/{UserId}/routing-profile"),
            path_params=[param[str]("UserId", user_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersRoutingProfileRequest | UsersRoutingProfileRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_user_routing_profile_error_mapper,
            request_options=request_options,
        )


class AsyncRoutingProfilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_routing_profile(
        self,
        instance_id: str,
        *,
        body: RoutingProfilesRequest | RoutingProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRoutingProfileResponse, CreateRoutingProfileErrorBody]:
        """Creates a new routing profile.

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
            url_template=self._server.default("/routing-profiles/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RoutingProfilesRequest | RoutingProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRoutingProfileResponse],
            error_mapper=create_routing_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_routing_profile(
        self, instance_id: str, routing_profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteRoutingProfileErrorBody]:
        """Deletes a routing profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/routing-profiles/{InstanceId}/{RoutingProfileId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("RoutingProfileId", routing_profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_routing_profile_error_mapper,
            request_options=request_options,
        )

    async def describe_routing_profile(
        self, instance_id: str, routing_profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeRoutingProfileResponse, DescribeRoutingProfileErrorBody]:
        """Describes the specified routing profile. DescribeRoutingProfile does not populate AssociatedQueueIds in its
        response. The example Response Syntax shown on this page is incorrect; we are working to update it.
        SearchRoutingProfiles does include AssociatedQueueIds.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            routing_profile_id: The identifier of the routing profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/routing-profiles/{InstanceId}/{RoutingProfileId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("RoutingProfileId", routing_profile_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeRoutingProfileResponse],
            error_mapper=describe_routing_profile_error_mapper,
            request_options=request_options,
        )

    async def list_routing_profiles2(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRoutingProfilesResponse, ListRoutingProfiles2ErrorBody]:
        """Provides summary information about the routing profiles for the specified Connect Customer instance. For more
        information about routing profiles, see Routing Profiles and Create a Routing Profile in the Connect Customer
        Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/routing-profiles-summary/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRoutingProfilesResponse],
            error_mapper=list_routing_profiles2_error_mapper,
            request_options=request_options,
        )

    async def update_user_routing_profile(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersRoutingProfileRequest | UsersRoutingProfileRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateUserRoutingProfileErrorBody]:
        """Assigns the specified routing profile to the specified user.

        Args:
            user_id: The identifier of the user account.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/users/{InstanceId}/{UserId}/routing-profile"),
            path_params=[param[str]("UserId", user_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersRoutingProfileRequest | UsersRoutingProfileRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_user_routing_profile_error_mapper,
            request_options=request_options,
        )
