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
from ..errors.associate_traffic_distribution_group_user_error import (
    AssociateTrafficDistributionGroupUserErrorBody,
    associate_traffic_distribution_group_user_error_mapper,
)
from ..errors.create_user_error import CreateUserErrorBody, create_user_error_mapper
from ..errors.delete_user_error import DeleteUserErrorBody, delete_user_error_mapper
from ..errors.describe_user_error import DescribeUserErrorBody, describe_user_error_mapper
from ..errors.disassociate_traffic_distribution_group_user_error import (
    DisassociateTrafficDistributionGroupUserErrorBody,
    disassociate_traffic_distribution_group_user_error_mapper,
)
from ..errors.get_federation_token2_error import GetFederationToken2ErrorBody, get_federation_token2_error_mapper
from ..errors.list_traffic_distribution_group_users_error import (
    ListTrafficDistributionGroupUsersErrorBody,
    list_traffic_distribution_group_users_error_mapper,
)
from ..errors.list_users2_error import ListUsers2ErrorBody, list_users2_error_mapper
from ..errors.put_user_status_error import PutUserStatusErrorBody, put_user_status_error_mapper
from ..errors.update_user_identity_info_error import (
    UpdateUserIdentityInfoErrorBody,
    update_user_identity_info_error_mapper,
)
from ..errors.update_user_routing_profile2_error import (
    UpdateUserRoutingProfile2ErrorBody,
    update_user_routing_profile2_error_mapper,
)
from ..models.create_user_response import CreateUserResponse
from ..models.describe_user_response import DescribeUserResponse
from ..models.get_federation_token_response import GetFederationTokenResponse
from ..models.list_traffic_distribution_group_users_response import ListTrafficDistributionGroupUsersResponse
from ..models.list_users_response import ListUsersResponse
from ..models.traffic_distribution_group_user_request import (
    TrafficDistributionGroupUserRequest,
    TrafficDistributionGroupUserRequestDict,
)
from ..models.users_identity_info_request import UsersIdentityInfoRequest, UsersIdentityInfoRequestDict
from ..models.users_request import UsersRequest, UsersRequestDict
from ..models.users_routing_profile_request import UsersRoutingProfileRequest, UsersRoutingProfileRequestDict
from ..models.users_status_request import UsersStatusRequest, UsersStatusRequestDict
from ..server.server import Server


class Users:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UsersWithRawResponse(client, server, auth)

    def associate_traffic_distribution_group_user(
        self,
        traffic_distribution_group_id: str,
        *,
        body: TrafficDistributionGroupUserRequest | TrafficDistributionGroupUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates an agent with a traffic distribution group. This API can be called only in the Region where the
        traffic distribution group is created.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN of the traffic distribution group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceConflictException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidRequestException |
                AccessDeniedException | ResourceNotFoundException | ResourceConflictException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_traffic_distribution_group_user(
                traffic_distribution_group_id, body=body, request_options=request_options
            ),
        )

    def create_user(
        self,
        instance_id: str,
        *,
        body: UsersRequest | UsersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateUserResponse:
        """Creates a user account for the specified Connect Customer instance. Certain UserIdentityInfo parameters are
        required in some situations. For example, Email, FirstName and LastName are required if you are using Connect
        Customer or SAML for identity management. Fields in PhoneConfig cannot be set simultaneously with their
        corresponding channel-specific configuration parameters. Specifically: PhoneConfig.AutoAccept conflicts with
        AutoAcceptConfigs PhoneConfig.AfterContactWorkTimeLimit conflicts with AfterContactWorkConfigs
        PhoneConfig.PhoneType and PhoneConfig.PhoneNumber conflict with PhoneNumberConfigs
        PhoneConfig.PersistentConnection conflicts with PersistentConnectionConfigs We recommend using channel-specific
        parameters such as AutoAcceptConfigs, AfterContactWorkConfigs, PhoneNumberConfigs, PersistentConnectionConfigs,
        and VoiceEnhancementConfigs for per-channel configuration. For information about how to create users using the
        Connect Customer admin website, see Add Users in the Connect Customer Administrator Guide.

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
        return unwrap(self._with_raw_response.create_user(instance_id, body=body, request_options=request_options))

    def delete_user(
        self, instance_id: str, user_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a user account from the specified Connect Customer instance. For information about what happens to a
        user's data when their account is deleted, see Delete Users from Your Connect Customer Instance in the Connect
        Customer Administrator Guide. After calling DeleteUser, call DeleteQuickConnect to delete any records related to
        the deleted users. This will help you: Avoid dangling resources that impact your service quotas. Remove deleted
        users so they don't appear to agents as transfer options. Avoid the disruption of other Connect Customer
        processes, such as instance replication and syncing if you're using Connect Customer Global Resiliency.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            user_id: The identifier of the user.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.delete_user(instance_id, user_id, request_options=request_options))

    def describe_user(
        self, user_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeUserResponse:
        """Describes the specified user. You can find the instance ID in the Connect Customer console (it’s the final
        part of the ARN). The console does not display the user IDs. Instead, list the users and note the IDs provided
        in the output.

        Args:
            user_id: The identifier of the user account.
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
        return unwrap(self._with_raw_response.describe_user(user_id, instance_id, request_options=request_options))

    def disassociate_traffic_distribution_group_user(
        self,
        traffic_distribution_group_id: str,
        user_id: str,
        instance_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates an agent from a traffic distribution group. This API can be called only in the Region where the
        traffic distribution group is created.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN of the traffic distribution group.
            user_id: The identifier for the user. This can be the ID or the ARN of the user.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceConflictException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidRequestException |
                AccessDeniedException | ResourceNotFoundException | ResourceConflictException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_traffic_distribution_group_user(
                traffic_distribution_group_id, user_id, instance_id, request_options=request_options
            ),
        )

    def get_federation_token2(
        self, instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetFederationTokenResponse:
        """Supports SAML sign-in for Connect Customer. Retrieves a token for federation. The token is for the Connect
        Customer user which corresponds to the IAM credentials that were used to invoke this action. For more
        information about how SAML sign-in works in Connect Customer, see Configure SAML with IAM for Connect Customer
        in the Connect Customer Administrator Guide. This API doesn't support root users. If you try to invoke
        GetFederationToken with root credentials, an error message similar to the following one appears: Provided
        identity: Principal: .... User: .... cannot be used for federation with Connect Customer

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException; UserNotFoundException ThrottlingException ``error``
                is ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.get_federation_token2(instance_id, request_options=request_options))

    def list_traffic_distribution_group_users(
        self,
        traffic_distribution_group_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTrafficDistributionGroupUsersResponse:
        """Lists traffic distribution group users.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN if the API is being called in the Region where the traffic distribution group was created. The ARN
                must be provided if the call is from the replicated Region.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_traffic_distribution_group_users(
                traffic_distribution_group_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_users2(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListUsersResponse:
        """Provides summary information about the users for the specified Connect Customer instance.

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
            self._with_raw_response.list_users2(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def put_user_status(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersStatusRequest | UsersStatusRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Changes the current status of a user or agent in Connect Customer. If the agent is currently handling a
        contact, this sets the agent's next status. For more information, see Agent status and Set your next status in
        the Connect Customer Administrator Guide.

        Args:
            user_id: The identifier of the user.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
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
            self._with_raw_response.put_user_status(user_id, instance_id, body=body, request_options=request_options)
        )

    def update_user_identity_info(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersIdentityInfoRequest | UsersIdentityInfoRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the identity information for the specified user. We strongly recommend limiting who has the ability
        to invoke UpdateUserIdentityInfo. Someone with that ability can change the login credentials of other users by
        changing their email address. This poses a security risk to your organization. They can change the email address
        of a user to the attacker's email address, and then reset the password through email. For more information, see
        Best Practices for Security Profiles in the Connect Customer Administrator Guide.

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
            self._with_raw_response.update_user_identity_info(
                user_id, instance_id, body=body, request_options=request_options
            ),
        )

    def update_user_routing_profile2(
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
            self._with_raw_response.update_user_routing_profile2(
                user_id, instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> UsersWithRawResponse:
        return self._with_raw_response


class AsyncUsers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUsersWithRawResponse(client, server, auth)

    async def associate_traffic_distribution_group_user(
        self,
        traffic_distribution_group_id: str,
        *,
        body: TrafficDistributionGroupUserRequest | TrafficDistributionGroupUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates an agent with a traffic distribution group. This API can be called only in the Region where the
        traffic distribution group is created.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN of the traffic distribution group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceConflictException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidRequestException |
                AccessDeniedException | ResourceNotFoundException | ResourceConflictException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_traffic_distribution_group_user(
                traffic_distribution_group_id, body=body, request_options=request_options
            ),
        )

    async def create_user(
        self,
        instance_id: str,
        *,
        body: UsersRequest | UsersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateUserResponse:
        """Creates a user account for the specified Connect Customer instance. Certain UserIdentityInfo parameters are
        required in some situations. For example, Email, FirstName and LastName are required if you are using Connect
        Customer or SAML for identity management. Fields in PhoneConfig cannot be set simultaneously with their
        corresponding channel-specific configuration parameters. Specifically: PhoneConfig.AutoAccept conflicts with
        AutoAcceptConfigs PhoneConfig.AfterContactWorkTimeLimit conflicts with AfterContactWorkConfigs
        PhoneConfig.PhoneType and PhoneConfig.PhoneNumber conflict with PhoneNumberConfigs
        PhoneConfig.PersistentConnection conflicts with PersistentConnectionConfigs We recommend using channel-specific
        parameters such as AutoAcceptConfigs, AfterContactWorkConfigs, PhoneNumberConfigs, PersistentConnectionConfigs,
        and VoiceEnhancementConfigs for per-channel configuration. For information about how to create users using the
        Connect Customer admin website, see Add Users in the Connect Customer Administrator Guide.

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
            await self._with_raw_response.create_user(instance_id, body=body, request_options=request_options)
        )

    async def delete_user(
        self, instance_id: str, user_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a user account from the specified Connect Customer instance. For information about what happens to a
        user's data when their account is deleted, see Delete Users from Your Connect Customer Instance in the Connect
        Customer Administrator Guide. After calling DeleteUser, call DeleteQuickConnect to delete any records related to
        the deleted users. This will help you: Avoid dangling resources that impact your service quotas. Remove deleted
        users so they don't appear to agents as transfer options. Avoid the disruption of other Connect Customer
        processes, such as instance replication and syncing if you're using Connect Customer Global Resiliency.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            user_id: The identifier of the user.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.delete_user(instance_id, user_id, request_options=request_options))

    async def describe_user(
        self, user_id: str, instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeUserResponse:
        """Describes the specified user. You can find the instance ID in the Connect Customer console (it’s the final
        part of the ARN). The console does not display the user IDs. Instead, list the users and note the IDs provided
        in the output.

        Args:
            user_id: The identifier of the user account.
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
            await self._with_raw_response.describe_user(user_id, instance_id, request_options=request_options)
        )

    async def disassociate_traffic_distribution_group_user(
        self,
        traffic_distribution_group_id: str,
        user_id: str,
        instance_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Disassociates an agent from a traffic distribution group. This API can be called only in the Region where the
        traffic distribution group is created.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN of the traffic distribution group.
            user_id: The identifier for the user. This can be the ID or the ARN of the user.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceConflictException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidRequestException |
                AccessDeniedException | ResourceNotFoundException | ResourceConflictException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_traffic_distribution_group_user(
                traffic_distribution_group_id, user_id, instance_id, request_options=request_options
            ),
        )

    async def get_federation_token2(
        self, instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetFederationTokenResponse:
        """Supports SAML sign-in for Connect Customer. Retrieves a token for federation. The token is for the Connect
        Customer user which corresponds to the IAM credentials that were used to invoke this action. For more
        information about how SAML sign-in works in Connect Customer, see Configure SAML with IAM for Connect Customer
        in the Connect Customer Administrator Guide. This API doesn't support root users. If you try to invoke
        GetFederationToken with root credentials, an error message similar to the following one appears: Provided
        identity: Principal: .... User: .... cannot be used for federation with Connect Customer

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException; UserNotFoundException ThrottlingException ``error``
                is ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.get_federation_token2(instance_id, request_options=request_options))

    async def list_traffic_distribution_group_users(
        self,
        traffic_distribution_group_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTrafficDistributionGroupUsersResponse:
        """Lists traffic distribution group users.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN if the API is being called in the Region where the traffic distribution group was created. The ARN
                must be provided if the call is from the replicated Region.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_traffic_distribution_group_users(
                traffic_distribution_group_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_users2(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListUsersResponse:
        """Provides summary information about the users for the specified Connect Customer instance.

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
            await self._with_raw_response.list_users2(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def put_user_status(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersStatusRequest | UsersStatusRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Changes the current status of a user or agent in Connect Customer. If the agent is currently handling a
        contact, this sets the agent's next status. For more information, see Agent status and Set your next status in
        the Connect Customer Administrator Guide.

        Args:
            user_id: The identifier of the user.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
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
            await self._with_raw_response.put_user_status(
                user_id, instance_id, body=body, request_options=request_options
            ),
        )

    async def update_user_identity_info(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersIdentityInfoRequest | UsersIdentityInfoRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the identity information for the specified user. We strongly recommend limiting who has the ability
        to invoke UpdateUserIdentityInfo. Someone with that ability can change the login credentials of other users by
        changing their email address. This poses a security risk to your organization. They can change the email address
        of a user to the attacker's email address, and then reset the password through email. For more information, see
        Best Practices for Security Profiles in the Connect Customer Administrator Guide.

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
            await self._with_raw_response.update_user_identity_info(
                user_id, instance_id, body=body, request_options=request_options
            ),
        )

    async def update_user_routing_profile2(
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
            await self._with_raw_response.update_user_routing_profile2(
                user_id, instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncUsersWithRawResponse:
        return self._with_raw_response


class UsersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_traffic_distribution_group_user(
        self,
        traffic_distribution_group_id: str,
        *,
        body: TrafficDistributionGroupUserRequest | TrafficDistributionGroupUserRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateTrafficDistributionGroupUserErrorBody]:
        """Associates an agent with a traffic distribution group. This API can be called only in the Region where the
        traffic distribution group is created.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN of the traffic distribution group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/traffic-distribution-group/{TrafficDistributionGroupId}/user"),
            path_params=[param[str]("TrafficDistributionGroupId", traffic_distribution_group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrafficDistributionGroupUserRequest | TrafficDistributionGroupUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_traffic_distribution_group_user_error_mapper,
            request_options=request_options,
        )

    def create_user(
        self,
        instance_id: str,
        *,
        body: UsersRequest | UsersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateUserResponse, CreateUserErrorBody]:
        """Creates a user account for the specified Connect Customer instance. Certain UserIdentityInfo parameters are
        required in some situations. For example, Email, FirstName and LastName are required if you are using Connect
        Customer or SAML for identity management. Fields in PhoneConfig cannot be set simultaneously with their
        corresponding channel-specific configuration parameters. Specifically: PhoneConfig.AutoAccept conflicts with
        AutoAcceptConfigs PhoneConfig.AfterContactWorkTimeLimit conflicts with AfterContactWorkConfigs
        PhoneConfig.PhoneType and PhoneConfig.PhoneNumber conflict with PhoneNumberConfigs
        PhoneConfig.PersistentConnection conflicts with PersistentConnectionConfigs We recommend using channel-specific
        parameters such as AutoAcceptConfigs, AfterContactWorkConfigs, PhoneNumberConfigs, PersistentConnectionConfigs,
        and VoiceEnhancementConfigs for per-channel configuration. For information about how to create users using the
        Connect Customer admin website, see Add Users in the Connect Customer Administrator Guide.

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
            url_template=self._server.default("/users/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersRequest | UsersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateUserResponse],
            error_mapper=create_user_error_mapper,
            request_options=request_options,
        )

    def delete_user(
        self, instance_id: str, user_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteUserErrorBody]:
        """Deletes a user account from the specified Connect Customer instance. For information about what happens to a
        user's data when their account is deleted, see Delete Users from Your Connect Customer Instance in the Connect
        Customer Administrator Guide. After calling DeleteUser, call DeleteQuickConnect to delete any records related to
        the deleted users. This will help you: Avoid dangling resources that impact your service quotas. Remove deleted
        users so they don't appear to agents as transfer options. Avoid the disruption of other Connect Customer
        processes, such as instance replication and syncing if you're using Connect Customer Global Resiliency.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            user_id: The identifier of the user.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/users/{InstanceId}/{UserId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("UserId", user_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_user_error_mapper,
            request_options=request_options,
        )

    def describe_user(
        self, user_id: str, instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeUserResponse, DescribeUserErrorBody]:
        """Describes the specified user. You can find the instance ID in the Connect Customer console (it’s the final
        part of the ARN). The console does not display the user IDs. Instead, list the users and note the IDs provided
        in the output.

        Args:
            user_id: The identifier of the user account.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/users/{InstanceId}/{UserId}"),
            path_params=[param[str]("UserId", user_id), param[str]("InstanceId", instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeUserResponse],
            error_mapper=describe_user_error_mapper,
            request_options=request_options,
        )

    def disassociate_traffic_distribution_group_user(
        self,
        traffic_distribution_group_id: str,
        user_id: str,
        instance_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateTrafficDistributionGroupUserErrorBody]:
        """Disassociates an agent from a traffic distribution group. This API can be called only in the Region where the
        traffic distribution group is created.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN of the traffic distribution group.
            user_id: The identifier for the user. This can be the ID or the ARN of the user.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/traffic-distribution-group/{TrafficDistributionGroupId}/user"),
            path_params=[param[str]("TrafficDistributionGroupId", traffic_distribution_group_id)],
            query_params=[param[str]("UserId", user_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_traffic_distribution_group_user_error_mapper,
            request_options=request_options,
        )

    def get_federation_token2(
        self, instance_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetFederationTokenResponse, GetFederationToken2ErrorBody]:
        """Supports SAML sign-in for Connect Customer. Retrieves a token for federation. The token is for the Connect
        Customer user which corresponds to the IAM credentials that were used to invoke this action. For more
        information about how SAML sign-in works in Connect Customer, see Configure SAML with IAM for Connect Customer
        in the Connect Customer Administrator Guide. This API doesn't support root users. If you try to invoke
        GetFederationToken with root credentials, an error message similar to the following one appears: Provided
        identity: Principal: .... User: .... cannot be used for federation with Connect Customer

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/user/federate/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFederationTokenResponse],
            error_mapper=get_federation_token2_error_mapper,
            request_options=request_options,
        )

    def list_traffic_distribution_group_users(
        self,
        traffic_distribution_group_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTrafficDistributionGroupUsersResponse, ListTrafficDistributionGroupUsersErrorBody]:
        """Lists traffic distribution group users.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN if the API is being called in the Region where the traffic distribution group was created. The ARN
                must be provided if the call is from the replicated Region.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/traffic-distribution-group/{TrafficDistributionGroupId}/user"),
            path_params=[param[str]("TrafficDistributionGroupId", traffic_distribution_group_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTrafficDistributionGroupUsersResponse],
            error_mapper=list_traffic_distribution_group_users_error_mapper,
            request_options=request_options,
        )

    def list_users2(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListUsersResponse, ListUsers2ErrorBody]:
        """Provides summary information about the users for the specified Connect Customer instance.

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
            url_template=self._server.default("/users-summary/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListUsersResponse],
            error_mapper=list_users2_error_mapper,
            request_options=request_options,
        )

    def put_user_status(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersStatusRequest | UsersStatusRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutUserStatusErrorBody]:
        """Changes the current status of a user or agent in Connect Customer. If the agent is currently handling a
        contact, this sets the agent's next status. For more information, see Agent status and Set your next status in
        the Connect Customer Administrator Guide.

        Args:
            user_id: The identifier of the user.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/users/{InstanceId}/{UserId}/status"),
            path_params=[param[str]("UserId", user_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersStatusRequest | UsersStatusRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=put_user_status_error_mapper,
            request_options=request_options,
        )

    def update_user_identity_info(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersIdentityInfoRequest | UsersIdentityInfoRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateUserIdentityInfoErrorBody]:
        """Updates the identity information for the specified user. We strongly recommend limiting who has the ability
        to invoke UpdateUserIdentityInfo. Someone with that ability can change the login credentials of other users by
        changing their email address. This poses a security risk to your organization. They can change the email address
        of a user to the attacker's email address, and then reset the password through email. For more information, see
        Best Practices for Security Profiles in the Connect Customer Administrator Guide.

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
            url_template=self._server.default("/users/{InstanceId}/{UserId}/identity-info"),
            path_params=[param[str]("UserId", user_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersIdentityInfoRequest | UsersIdentityInfoRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_user_identity_info_error_mapper,
            request_options=request_options,
        )

    def update_user_routing_profile2(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersRoutingProfileRequest | UsersRoutingProfileRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateUserRoutingProfile2ErrorBody]:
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
            error_mapper=update_user_routing_profile2_error_mapper,
            request_options=request_options,
        )


class AsyncUsersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_traffic_distribution_group_user(
        self,
        traffic_distribution_group_id: str,
        *,
        body: TrafficDistributionGroupUserRequest | TrafficDistributionGroupUserRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateTrafficDistributionGroupUserErrorBody]:
        """Associates an agent with a traffic distribution group. This API can be called only in the Region where the
        traffic distribution group is created.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN of the traffic distribution group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/traffic-distribution-group/{TrafficDistributionGroupId}/user"),
            path_params=[param[str]("TrafficDistributionGroupId", traffic_distribution_group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrafficDistributionGroupUserRequest | TrafficDistributionGroupUserRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_traffic_distribution_group_user_error_mapper,
            request_options=request_options,
        )

    async def create_user(
        self,
        instance_id: str,
        *,
        body: UsersRequest | UsersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateUserResponse, CreateUserErrorBody]:
        """Creates a user account for the specified Connect Customer instance. Certain UserIdentityInfo parameters are
        required in some situations. For example, Email, FirstName and LastName are required if you are using Connect
        Customer or SAML for identity management. Fields in PhoneConfig cannot be set simultaneously with their
        corresponding channel-specific configuration parameters. Specifically: PhoneConfig.AutoAccept conflicts with
        AutoAcceptConfigs PhoneConfig.AfterContactWorkTimeLimit conflicts with AfterContactWorkConfigs
        PhoneConfig.PhoneType and PhoneConfig.PhoneNumber conflict with PhoneNumberConfigs
        PhoneConfig.PersistentConnection conflicts with PersistentConnectionConfigs We recommend using channel-specific
        parameters such as AutoAcceptConfigs, AfterContactWorkConfigs, PhoneNumberConfigs, PersistentConnectionConfigs,
        and VoiceEnhancementConfigs for per-channel configuration. For information about how to create users using the
        Connect Customer admin website, see Add Users in the Connect Customer Administrator Guide.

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
            url_template=self._server.default("/users/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersRequest | UsersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateUserResponse],
            error_mapper=create_user_error_mapper,
            request_options=request_options,
        )

    async def delete_user(
        self, instance_id: str, user_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteUserErrorBody]:
        """Deletes a user account from the specified Connect Customer instance. For information about what happens to a
        user's data when their account is deleted, see Delete Users from Your Connect Customer Instance in the Connect
        Customer Administrator Guide. After calling DeleteUser, call DeleteQuickConnect to delete any records related to
        the deleted users. This will help you: Avoid dangling resources that impact your service quotas. Remove deleted
        users so they don't appear to agents as transfer options. Avoid the disruption of other Connect Customer
        processes, such as instance replication and syncing if you're using Connect Customer Global Resiliency.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            user_id: The identifier of the user.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/users/{InstanceId}/{UserId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("UserId", user_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_user_error_mapper,
            request_options=request_options,
        )

    async def describe_user(
        self, user_id: str, instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeUserResponse, DescribeUserErrorBody]:
        """Describes the specified user. You can find the instance ID in the Connect Customer console (it’s the final
        part of the ARN). The console does not display the user IDs. Instead, list the users and note the IDs provided
        in the output.

        Args:
            user_id: The identifier of the user account.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/users/{InstanceId}/{UserId}"),
            path_params=[param[str]("UserId", user_id), param[str]("InstanceId", instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeUserResponse],
            error_mapper=describe_user_error_mapper,
            request_options=request_options,
        )

    async def disassociate_traffic_distribution_group_user(
        self,
        traffic_distribution_group_id: str,
        user_id: str,
        instance_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DisassociateTrafficDistributionGroupUserErrorBody]:
        """Disassociates an agent from a traffic distribution group. This API can be called only in the Region where the
        traffic distribution group is created.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN of the traffic distribution group.
            user_id: The identifier for the user. This can be the ID or the ARN of the user.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/traffic-distribution-group/{TrafficDistributionGroupId}/user"),
            path_params=[param[str]("TrafficDistributionGroupId", traffic_distribution_group_id)],
            query_params=[param[str]("UserId", user_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_traffic_distribution_group_user_error_mapper,
            request_options=request_options,
        )

    async def get_federation_token2(
        self, instance_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetFederationTokenResponse, GetFederationToken2ErrorBody]:
        """Supports SAML sign-in for Connect Customer. Retrieves a token for federation. The token is for the Connect
        Customer user which corresponds to the IAM credentials that were used to invoke this action. For more
        information about how SAML sign-in works in Connect Customer, see Configure SAML with IAM for Connect Customer
        in the Connect Customer Administrator Guide. This API doesn't support root users. If you try to invoke
        GetFederationToken with root credentials, an error message similar to the following one appears: Provided
        identity: Principal: .... User: .... cannot be used for federation with Connect Customer

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/user/federate/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFederationTokenResponse],
            error_mapper=get_federation_token2_error_mapper,
            request_options=request_options,
        )

    async def list_traffic_distribution_group_users(
        self,
        traffic_distribution_group_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTrafficDistributionGroupUsersResponse, ListTrafficDistributionGroupUsersErrorBody]:
        """Lists traffic distribution group users.

        Args:
            traffic_distribution_group_id: The identifier of the traffic distribution group. This can be the ID or the
                ARN if the API is being called in the Region where the traffic distribution group was created. The ARN
                must be provided if the call is from the replicated Region.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/traffic-distribution-group/{TrafficDistributionGroupId}/user"),
            path_params=[param[str]("TrafficDistributionGroupId", traffic_distribution_group_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTrafficDistributionGroupUsersResponse],
            error_mapper=list_traffic_distribution_group_users_error_mapper,
            request_options=request_options,
        )

    async def list_users2(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListUsersResponse, ListUsers2ErrorBody]:
        """Provides summary information about the users for the specified Connect Customer instance.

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
            url_template=self._server.default("/users-summary/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListUsersResponse],
            error_mapper=list_users2_error_mapper,
            request_options=request_options,
        )

    async def put_user_status(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersStatusRequest | UsersStatusRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutUserStatusErrorBody]:
        """Changes the current status of a user or agent in Connect Customer. If the agent is currently handling a
        contact, this sets the agent's next status. For more information, see Agent status and Set your next status in
        the Connect Customer Administrator Guide.

        Args:
            user_id: The identifier of the user.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/users/{InstanceId}/{UserId}/status"),
            path_params=[param[str]("UserId", user_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersStatusRequest | UsersStatusRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=put_user_status_error_mapper,
            request_options=request_options,
        )

    async def update_user_identity_info(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersIdentityInfoRequest | UsersIdentityInfoRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateUserIdentityInfoErrorBody]:
        """Updates the identity information for the specified user. We strongly recommend limiting who has the ability
        to invoke UpdateUserIdentityInfo. Someone with that ability can change the login credentials of other users by
        changing their email address. This poses a security risk to your organization. They can change the email address
        of a user to the attacker's email address, and then reset the password through email. For more information, see
        Best Practices for Security Profiles in the Connect Customer Administrator Guide.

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
            url_template=self._server.default("/users/{InstanceId}/{UserId}/identity-info"),
            path_params=[param[str]("UserId", user_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UsersIdentityInfoRequest | UsersIdentityInfoRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_user_identity_info_error_mapper,
            request_options=request_options,
        )

    async def update_user_routing_profile2(
        self,
        user_id: str,
        instance_id: str,
        *,
        body: UsersRoutingProfileRequest | UsersRoutingProfileRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateUserRoutingProfile2ErrorBody]:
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
            error_mapper=update_user_routing_profile2_error_mapper,
            request_options=request_options,
        )
