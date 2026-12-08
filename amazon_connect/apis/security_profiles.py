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
from ..errors.create_security_profile_error import CreateSecurityProfileErrorBody, create_security_profile_error_mapper
from ..errors.delete_security_profile_error import DeleteSecurityProfileErrorBody, delete_security_profile_error_mapper
from ..errors.describe_security_profile_error import (
    DescribeSecurityProfileErrorBody,
    describe_security_profile_error_mapper,
)
from ..errors.list_security_profiles2_error import ListSecurityProfiles2ErrorBody, list_security_profiles2_error_mapper
from ..errors.update_security_profile_error import UpdateSecurityProfileErrorBody, update_security_profile_error_mapper
from ..errors.update_user_security_profiles_error import (
    UpdateUserSecurityProfilesErrorBody,
    update_user_security_profiles_error_mapper,
)
from ..models.create_security_profile_response import CreateSecurityProfileResponse
from ..models.describe_security_profile_response import DescribeSecurityProfileResponse
from ..models.list_security_profiles_response import ListSecurityProfilesResponse
from ..models.security_profiles_request import SecurityProfilesRequest, SecurityProfilesRequestDict
from ..models.security_profiles_request_update_security_profile import (
    SecurityProfilesRequestUpdateSecurityProfile,
    SecurityProfilesRequestUpdateSecurityProfileDict,
)
from ..models.users_security_profiles_request import UsersSecurityProfilesRequest, UsersSecurityProfilesRequestDict
from ..server.server import Server


class SecurityProfiles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SecurityProfilesWithRawResponse(client, server, auth)

    def create_security_profile(
        self,
        instance_id: str,
        *,
        body: SecurityProfilesRequest | SecurityProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSecurityProfileResponse:
        """Creates a security profile. For information about security profiles, see Security Profiles in the Connect
        Customer Administrator Guide. For a mapping of the API name and user interface name of the security profile
        permissions, see List of security profile permissions.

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
            self._with_raw_response.create_security_profile(instance_id, body=body, request_options=request_options)
        )

    def delete_security_profile(
        self, instance_id: str, security_profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a security profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            security_profile_id: The identifier for the security profle.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceInUseException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ResourceInUseException
                | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_security_profile(
                instance_id, security_profile_id, request_options=request_options
            ),
        )

    def describe_security_profile(
        self, security_profile_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeSecurityProfileResponse:
        """Gets basic information about the security profile. For information about security profiles, see Security
        Profiles in the Connect Customer Administrator Guide. For a mapping of the API name and user interface name of
        the security profile permissions, see List of security profile permissions.

        Args:
            security_profile_id: The identifier for the security profle.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_security_profile(
                security_profile_id, instance_id, request_options=request_options
            ),
        )

    def list_security_profiles2(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSecurityProfilesResponse:
        """Provides summary information about the security profiles for the specified Connect Customer instance. For
        more information about security profiles, see Security Profiles in the Connect Customer Administrator Guide. For
        a mapping of the API name and user interface name of the security profile permissions, see List of security
        profile permissions.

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
            self._with_raw_response.list_security_profiles2(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_security_profile(
        self,
        security_profile_id: str,
        instance_id: str,
        *,
        body: (
            SecurityProfilesRequestUpdateSecurityProfile | SecurityProfilesRequestUpdateSecurityProfileDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates a security profile. For information about security profiles, see Security Profiles in the Connect
        Customer Administrator Guide. For a mapping of the API name and user interface name of the security profile
        permissions, see List of security profile permissions.

        Args:
            security_profile_id: The identifier for the security profle.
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
            self._with_raw_response.update_security_profile(
                security_profile_id, instance_id, body=body, request_options=request_options
            ),
        )

    def update_user_security_profiles(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersSecurityProfilesRequest | UsersSecurityProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Assigns the specified security profiles to the specified user.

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
            self._with_raw_response.update_user_security_profiles(
                user_id, instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> SecurityProfilesWithRawResponse:
        return self._with_raw_response


class AsyncSecurityProfiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSecurityProfilesWithRawResponse(client, server, auth)

    async def create_security_profile(
        self,
        instance_id: str,
        *,
        body: SecurityProfilesRequest | SecurityProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSecurityProfileResponse:
        """Creates a security profile. For information about security profiles, see Security Profiles in the Connect
        Customer Administrator Guide. For a mapping of the API name and user interface name of the security profile
        permissions, see List of security profile permissions.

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
            await self._with_raw_response.create_security_profile(
                instance_id, body=body, request_options=request_options
            ),
        )

    async def delete_security_profile(
        self, instance_id: str, security_profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a security profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            security_profile_id: The identifier for the security profle.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceInUseException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ResourceInUseException
                | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_security_profile(
                instance_id, security_profile_id, request_options=request_options
            ),
        )

    async def describe_security_profile(
        self, security_profile_id: str, instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeSecurityProfileResponse:
        """Gets basic information about the security profile. For information about security profiles, see Security
        Profiles in the Connect Customer Administrator Guide. For a mapping of the API name and user interface name of
        the security profile permissions, see List of security profile permissions.

        Args:
            security_profile_id: The identifier for the security profle.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_security_profile(
                security_profile_id, instance_id, request_options=request_options
            ),
        )

    async def list_security_profiles2(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSecurityProfilesResponse:
        """Provides summary information about the security profiles for the specified Connect Customer instance. For
        more information about security profiles, see Security Profiles in the Connect Customer Administrator Guide. For
        a mapping of the API name and user interface name of the security profile permissions, see List of security
        profile permissions.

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
            await self._with_raw_response.list_security_profiles2(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_security_profile(
        self,
        security_profile_id: str,
        instance_id: str,
        *,
        body: (
            SecurityProfilesRequestUpdateSecurityProfile | SecurityProfilesRequestUpdateSecurityProfileDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates a security profile. For information about security profiles, see Security Profiles in the Connect
        Customer Administrator Guide. For a mapping of the API name and user interface name of the security profile
        permissions, see List of security profile permissions.

        Args:
            security_profile_id: The identifier for the security profle.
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
            await self._with_raw_response.update_security_profile(
                security_profile_id, instance_id, body=body, request_options=request_options
            ),
        )

    async def update_user_security_profiles(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersSecurityProfilesRequest | UsersSecurityProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Assigns the specified security profiles to the specified user.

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
            await self._with_raw_response.update_user_security_profiles(
                user_id, instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSecurityProfilesWithRawResponse:
        return self._with_raw_response


class SecurityProfilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_security_profile(
        self,
        instance_id: str,
        *,
        body: SecurityProfilesRequest | SecurityProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSecurityProfileResponse, CreateSecurityProfileErrorBody]:
        """Creates a security profile. For information about security profiles, see Security Profiles in the Connect
        Customer Administrator Guide. For a mapping of the API name and user interface name of the security profile
        permissions, see List of security profile permissions.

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
            url_template=self._server.default("/security-profiles/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SecurityProfilesRequest | SecurityProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSecurityProfileResponse],
            error_mapper=create_security_profile_error_mapper,
            request_options=request_options,
        )

    def delete_security_profile(
        self, instance_id: str, security_profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteSecurityProfileErrorBody]:
        """Deletes a security profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            security_profile_id: The identifier for the security profle.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/security-profiles/{InstanceId}/{SecurityProfileId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("SecurityProfileId", security_profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_security_profile_error_mapper,
            request_options=request_options,
        )

    def describe_security_profile(
        self, security_profile_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeSecurityProfileResponse, DescribeSecurityProfileErrorBody]:
        """Gets basic information about the security profile. For information about security profiles, see Security
        Profiles in the Connect Customer Administrator Guide. For a mapping of the API name and user interface name of
        the security profile permissions, see List of security profile permissions.

        Args:
            security_profile_id: The identifier for the security profle.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/security-profiles/{InstanceId}/{SecurityProfileId}"),
            path_params=[param[str]("SecurityProfileId", security_profile_id), param[str]("InstanceId", instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeSecurityProfileResponse],
            error_mapper=describe_security_profile_error_mapper,
            request_options=request_options,
        )

    def list_security_profiles2(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSecurityProfilesResponse, ListSecurityProfiles2ErrorBody]:
        """Provides summary information about the security profiles for the specified Connect Customer instance. For
        more information about security profiles, see Security Profiles in the Connect Customer Administrator Guide. For
        a mapping of the API name and user interface name of the security profile permissions, see List of security
        profile permissions.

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
            url_template=self._server.default("/security-profiles-summary/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSecurityProfilesResponse],
            error_mapper=list_security_profiles2_error_mapper,
            request_options=request_options,
        )

    def update_security_profile(
        self,
        security_profile_id: str,
        instance_id: str,
        *,
        body: (
            SecurityProfilesRequestUpdateSecurityProfile | SecurityProfilesRequestUpdateSecurityProfileDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateSecurityProfileErrorBody]:
        """Updates a security profile. For information about security profiles, see Security Profiles in the Connect
        Customer Administrator Guide. For a mapping of the API name and user interface name of the security profile
        permissions, see List of security profile permissions.

        Args:
            security_profile_id: The identifier for the security profle.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/security-profiles/{InstanceId}/{SecurityProfileId}"),
            path_params=[param[str]("SecurityProfileId", security_profile_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                SecurityProfilesRequestUpdateSecurityProfile | SecurityProfilesRequestUpdateSecurityProfileDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_security_profile_error_mapper,
            request_options=request_options,
        )

    def update_user_security_profiles(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersSecurityProfilesRequest | UsersSecurityProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateUserSecurityProfilesErrorBody]:
        """Assigns the specified security profiles to the specified user.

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
            url_template=self._server.default("/users/{InstanceId}/{UserId}/security-profiles"),
            path_params=[param[str]("UserId", user_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersSecurityProfilesRequest | UsersSecurityProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_user_security_profiles_error_mapper,
            request_options=request_options,
        )


class AsyncSecurityProfilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_security_profile(
        self,
        instance_id: str,
        *,
        body: SecurityProfilesRequest | SecurityProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSecurityProfileResponse, CreateSecurityProfileErrorBody]:
        """Creates a security profile. For information about security profiles, see Security Profiles in the Connect
        Customer Administrator Guide. For a mapping of the API name and user interface name of the security profile
        permissions, see List of security profile permissions.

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
            url_template=self._server.default("/security-profiles/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SecurityProfilesRequest | SecurityProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSecurityProfileResponse],
            error_mapper=create_security_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_security_profile(
        self, instance_id: str, security_profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteSecurityProfileErrorBody]:
        """Deletes a security profile.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            security_profile_id: The identifier for the security profle.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/security-profiles/{InstanceId}/{SecurityProfileId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("SecurityProfileId", security_profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_security_profile_error_mapper,
            request_options=request_options,
        )

    async def describe_security_profile(
        self, security_profile_id: str, instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeSecurityProfileResponse, DescribeSecurityProfileErrorBody]:
        """Gets basic information about the security profile. For information about security profiles, see Security
        Profiles in the Connect Customer Administrator Guide. For a mapping of the API name and user interface name of
        the security profile permissions, see List of security profile permissions.

        Args:
            security_profile_id: The identifier for the security profle.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/security-profiles/{InstanceId}/{SecurityProfileId}"),
            path_params=[param[str]("SecurityProfileId", security_profile_id), param[str]("InstanceId", instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeSecurityProfileResponse],
            error_mapper=describe_security_profile_error_mapper,
            request_options=request_options,
        )

    async def list_security_profiles2(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSecurityProfilesResponse, ListSecurityProfiles2ErrorBody]:
        """Provides summary information about the security profiles for the specified Connect Customer instance. For
        more information about security profiles, see Security Profiles in the Connect Customer Administrator Guide. For
        a mapping of the API name and user interface name of the security profile permissions, see List of security
        profile permissions.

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
            url_template=self._server.default("/security-profiles-summary/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSecurityProfilesResponse],
            error_mapper=list_security_profiles2_error_mapper,
            request_options=request_options,
        )

    async def update_security_profile(
        self,
        security_profile_id: str,
        instance_id: str,
        *,
        body: (
            SecurityProfilesRequestUpdateSecurityProfile | SecurityProfilesRequestUpdateSecurityProfileDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateSecurityProfileErrorBody]:
        """Updates a security profile. For information about security profiles, see Security Profiles in the Connect
        Customer Administrator Guide. For a mapping of the API name and user interface name of the security profile
        permissions, see List of security profile permissions.

        Args:
            security_profile_id: The identifier for the security profle.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/security-profiles/{InstanceId}/{SecurityProfileId}"),
            path_params=[param[str]("SecurityProfileId", security_profile_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                SecurityProfilesRequestUpdateSecurityProfile | SecurityProfilesRequestUpdateSecurityProfileDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_security_profile_error_mapper,
            request_options=request_options,
        )

    async def update_user_security_profiles(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersSecurityProfilesRequest | UsersSecurityProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateUserSecurityProfilesErrorBody]:
        """Assigns the specified security profiles to the specified user.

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
            url_template=self._server.default("/users/{InstanceId}/{UserId}/security-profiles"),
            path_params=[param[str]("UserId", user_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersSecurityProfilesRequest | UsersSecurityProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_user_security_profiles_error_mapper,
            request_options=request_options,
        )
