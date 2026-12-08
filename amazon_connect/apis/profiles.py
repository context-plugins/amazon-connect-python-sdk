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
from ..errors.add_profile_key_error import AddProfileKeyErrorBody, add_profile_key_error_mapper
from ..errors.batch_put_profile_object_error import (
    BatchPutProfileObjectErrorBody,
    batch_put_profile_object_error_mapper,
)
from ..errors.create_profile_error import CreateProfileErrorBody, create_profile_error_mapper
from ..errors.delete_profile_error import DeleteProfileErrorBody, delete_profile_error_mapper
from ..errors.delete_profile_key_error import DeleteProfileKeyErrorBody, delete_profile_key_error_mapper
from ..errors.delete_profile_object_error import DeleteProfileObjectErrorBody, delete_profile_object_error_mapper
from ..errors.list_profile_history_records_error import (
    ListProfileHistoryRecordsErrorBody,
    list_profile_history_records_error_mapper,
)
from ..errors.list_profile_objects_error import ListProfileObjectsErrorBody, list_profile_objects_error_mapper
from ..errors.list_rule_based_matches_error import ListRuleBasedMatchesErrorBody, list_rule_based_matches_error_mapper
from ..errors.merge_profiles_error import MergeProfilesErrorBody, merge_profiles_error_mapper
from ..errors.put_profile_object_error import PutProfileObjectErrorBody, put_profile_object_error_mapper
from ..errors.search_profiles_error import SearchProfilesErrorBody, search_profiles_error_mapper
from ..errors.update_profile_error import UpdateProfileErrorBody, update_profile_error_mapper
from ..models.add_profile_key_response import AddProfileKeyResponse
from ..models.batch_put_profile_object_response import BatchPutProfileObjectResponse
from ..models.create_profile_response import CreateProfileResponse, CreateProfileResponseDict
from ..models.delete_profile_key_response import DeleteProfileKeyResponse
from ..models.delete_profile_object_response import DeleteProfileObjectResponse
from ..models.delete_profile_response import DeleteProfileResponse
from ..models.domains_profiles_history_records_request import (
    DomainsProfilesHistoryRecordsRequest,
    DomainsProfilesHistoryRecordsRequestDict,
)
from ..models.domains_profiles_keys_delete_request import (
    DomainsProfilesKeysDeleteRequest,
    DomainsProfilesKeysDeleteRequestDict,
)
from ..models.domains_profiles_keys_request import DomainsProfilesKeysRequest, DomainsProfilesKeysRequestDict
from ..models.domains_profiles_objects_batch_put_profile_object_request import (
    DomainsProfilesObjectsBatchPutProfileObjectRequest,
    DomainsProfilesObjectsBatchPutProfileObjectRequestDict,
)
from ..models.domains_profiles_objects_delete_request import (
    DomainsProfilesObjectsDeleteRequest,
    DomainsProfilesObjectsDeleteRequestDict,
)
from ..models.domains_profiles_objects_merge_request import (
    DomainsProfilesObjectsMergeRequest,
    DomainsProfilesObjectsMergeRequestDict,
)
from ..models.domains_profiles_objects_request import DomainsProfilesObjectsRequest, DomainsProfilesObjectsRequestDict
from ..models.domains_profiles_objects_request_put_profile_object import (
    DomainsProfilesObjectsRequestPutProfileObject,
    DomainsProfilesObjectsRequestPutProfileObjectDict,
)
from ..models.domains_profiles_request import DomainsProfilesRequest, DomainsProfilesRequestDict
from ..models.domains_profiles_request_update_profile import (
    DomainsProfilesRequestUpdateProfile,
    DomainsProfilesRequestUpdateProfileDict,
)
from ..models.domains_profiles_search_request import DomainsProfilesSearchRequest, DomainsProfilesSearchRequestDict
from ..models.list_profile_history_records_response import ListProfileHistoryRecordsResponse
from ..models.list_profile_objects_response import ListProfileObjectsResponse
from ..models.list_rule_based_matches_response import ListRuleBasedMatchesResponse
from ..models.merge_profiles_response import MergeProfilesResponse
from ..models.put_profile_object_response import PutProfileObjectResponse
from ..models.search_profiles_response import SearchProfilesResponse
from ..models.update_profile_response import UpdateProfileResponse
from ..server.server import Server


class Profiles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProfilesWithRawResponse(client, server, auth)

    def add_profile_key(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesKeysRequest | DomainsProfilesKeysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AddProfileKeyResponse:
        """Associates a new key value with a specific profile, such as a Contact Record ContactId. A profile object can
        have a single unique key and any number of additional keys that can be used to identify the profile that it
        belongs to.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.add_profile_key(domain_name, body=body, request_options=request_options))

    def batch_put_profile_object(
        self,
        domain_name: str,
        *,
        body: (
            DomainsProfilesObjectsBatchPutProfileObjectRequest
            | DomainsProfilesObjectsBatchPutProfileObjectRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchPutProfileObjectResponse:
        """Adds multiple profile objects to a domain of a given ObjectType in a single API call. When adding a specific
        profile object, like a Contact Record, an inferred profile can get created if it is not mapped to an existing
        profile. The resulting profile will only have a phone number populated in the standard ProfileObject. Any
        additional Contact Records with the same phone number will be mapped to the same inferred profile. When a
        ProfileObject is created and if a ProfileObjectType already exists for the ProfileObject, it will provide data
        to a standard profile depending on the ProfileObjectType definition. BatchPutProfileObject needs an ObjectType,
        which can be created using PutProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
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
            self._with_raw_response.batch_put_profile_object(domain_name, body=body, request_options=request_options)
        )

    def create_profile(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesRequest | DomainsProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateProfileResponse:
        """Creates a standard profile. A standard profile represents the following attributes for a customer profile in
        a domain.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_profile(domain_name, body=body, request_options=request_options))

    def delete_profile(
        self,
        domain_name: str,
        *,
        body: CreateProfileResponse | CreateProfileResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteProfileResponse:
        """Deletes the standard customer profile and all data pertaining to the profile.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_profile(domain_name, body=body, request_options=request_options))

    def delete_profile_key(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesKeysDeleteRequest | DomainsProfilesKeysDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteProfileKeyResponse:
        """Removes a searchable key from a customer profile.

        Args:
            domain_name: The unique name of the domain.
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
            self._with_raw_response.delete_profile_key(domain_name, body=body, request_options=request_options)
        )

    def delete_profile_object(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesObjectsDeleteRequest | DomainsProfilesObjectsDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteProfileObjectResponse:
        """Removes an object associated with a profile of a given ProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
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
            self._with_raw_response.delete_profile_object(domain_name, body=body, request_options=request_options)
        )

    def list_profile_history_records(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DomainsProfilesHistoryRecordsRequest | DomainsProfilesHistoryRecordsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProfileHistoryRecordsResponse:
        """Returns a list of history records for a specific profile, for a specific domain.

        Args:
            domain_name: The unique name of the domain for which to return profile history records.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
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
            self._with_raw_response.list_profile_history_records(
                domain_name, next_token=next_token, max_results=max_results, body=body, request_options=request_options
            ),
        )

    def list_profile_objects(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DomainsProfilesObjectsRequest | DomainsProfilesObjectsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProfileObjectsResponse:
        """Returns a list of objects associated with a profile of a given ProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous call to ListProfileObjects.
            max_results: The maximum number of objects returned per page.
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
            self._with_raw_response.list_profile_objects(
                domain_name, next_token=next_token, max_results=max_results, body=body, request_options=request_options
            ),
        )

    def list_rule_based_matches(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRuleBasedMatchesResponse:
        """Returns a set of MatchIds that belong to the given domain.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous ListRuleBasedMatches API call.
            max_results: The maximum number of MatchIds returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_rule_based_matches(
                domain_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def merge_profiles(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesObjectsMergeRequest | DomainsProfilesObjectsMergeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> MergeProfilesResponse:
        """Runs an AWS Lambda job that does the following: All the profileKeys in the ProfileToBeMerged will be moved to
        the main profile. All the objects in the ProfileToBeMerged will be moved to the main profile. All the
        ProfileToBeMerged will be deleted at the end. All the profileKeys in the ProfileIdsToBeMerged will be moved to
        the main profile. Standard fields are merged as follows: Fields are always "union"-ed if there are no conflicts
        in standard fields or attributeKeys. When there are conflicting fields: If no SourceProfileIds entry is
        specified, the main Profile value is always taken. If a SourceProfileIds entry is specified, the specified
        profileId is always taken, even if it is a NULL value. You can use MergeProfiles together with GetMatches, which
        returns potentially matching profiles, or use it with the results of another matching system. After profiles
        have been merged, they cannot be separated (unmerged).

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerException ResourceNotFoundException ThrottlingException
                ``error`` is ``BadRequestException | ProfileResourceNotFoundException | ThrottlingException |
                ProfileInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.merge_profiles(domain_name, body=body, request_options=request_options))

    def put_profile_object(
        self,
        domain_name: str,
        *,
        body: (
            DomainsProfilesObjectsRequestPutProfileObject | DomainsProfilesObjectsRequestPutProfileObjectDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutProfileObjectResponse:
        """Adds additional objects to customer profiles of a given ObjectType. When adding a specific profile object,
        like a Contact Record, an inferred profile can get created if it is not mapped to an existing profile. The
        resulting profile will only have a phone number populated in the standard ProfileObject. Any additional Contact
        Records with the same phone number will be mapped to the same inferred profile. When a ProfileObject is created
        and if a ProfileObjectType already exists for the ProfileObject, it will provide data to a standard profile
        depending on the ProfileObjectType definition. PutProfileObject needs an ObjectType, which can be created using
        PutProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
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
            self._with_raw_response.put_profile_object(domain_name, body=body, request_options=request_options)
        )

    def search_profiles(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DomainsProfilesSearchRequest | DomainsProfilesSearchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchProfilesResponse:
        """Searches for profiles within a specific domain using one or more predefined search keys (e.g., _fullName,
        _phone, _email, _account, etc.) and/or custom-defined search keys. A search key is a data type pair that
        consists of a KeyName and Values list. This operation supports searching for profiles with a minimum of 1
        key-value(s) pair and up to 5 key-value(s) pairs using either AND or OR logic.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous SearchProfiles API call.
            max_results: The maximum number of objects returned per page. The default is 20 if this parameter is not
                included in the request.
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
            self._with_raw_response.search_profiles(
                domain_name, next_token=next_token, max_results=max_results, body=body, request_options=request_options
            ),
        )

    def update_profile(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesRequestUpdateProfile | DomainsProfilesRequestUpdateProfileDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateProfileResponse:
        """Updates the properties of a profile. The ProfileId is required for updating a customer profile. When calling
        the UpdateProfile API, specifying an empty string value means that any existing value will be removed. Not
        specifying a string value means that any value already there will be kept.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_profile(domain_name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ProfilesWithRawResponse:
        return self._with_raw_response


class AsyncProfiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProfilesWithRawResponse(client, server, auth)

    async def add_profile_key(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesKeysRequest | DomainsProfilesKeysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AddProfileKeyResponse:
        """Associates a new key value with a specific profile, such as a Contact Record ContactId. A profile object can
        have a single unique key and any number of additional keys that can be used to identify the profile that it
        belongs to.

        Args:
            domain_name: The unique name of the domain.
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
            await self._with_raw_response.add_profile_key(domain_name, body=body, request_options=request_options)
        )

    async def batch_put_profile_object(
        self,
        domain_name: str,
        *,
        body: (
            DomainsProfilesObjectsBatchPutProfileObjectRequest
            | DomainsProfilesObjectsBatchPutProfileObjectRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchPutProfileObjectResponse:
        """Adds multiple profile objects to a domain of a given ObjectType in a single API call. When adding a specific
        profile object, like a Contact Record, an inferred profile can get created if it is not mapped to an existing
        profile. The resulting profile will only have a phone number populated in the standard ProfileObject. Any
        additional Contact Records with the same phone number will be mapped to the same inferred profile. When a
        ProfileObject is created and if a ProfileObjectType already exists for the ProfileObject, it will provide data
        to a standard profile depending on the ProfileObjectType definition. BatchPutProfileObject needs an ObjectType,
        which can be created using PutProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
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
            await self._with_raw_response.batch_put_profile_object(
                domain_name, body=body, request_options=request_options
            ),
        )

    async def create_profile(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesRequest | DomainsProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateProfileResponse:
        """Creates a standard profile. A standard profile represents the following attributes for a customer profile in
        a domain.

        Args:
            domain_name: The unique name of the domain.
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
            await self._with_raw_response.create_profile(domain_name, body=body, request_options=request_options)
        )

    async def delete_profile(
        self,
        domain_name: str,
        *,
        body: CreateProfileResponse | CreateProfileResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteProfileResponse:
        """Deletes the standard customer profile and all data pertaining to the profile.

        Args:
            domain_name: The unique name of the domain.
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
            await self._with_raw_response.delete_profile(domain_name, body=body, request_options=request_options)
        )

    async def delete_profile_key(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesKeysDeleteRequest | DomainsProfilesKeysDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteProfileKeyResponse:
        """Removes a searchable key from a customer profile.

        Args:
            domain_name: The unique name of the domain.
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
            await self._with_raw_response.delete_profile_key(domain_name, body=body, request_options=request_options)
        )

    async def delete_profile_object(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesObjectsDeleteRequest | DomainsProfilesObjectsDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteProfileObjectResponse:
        """Removes an object associated with a profile of a given ProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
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
            await self._with_raw_response.delete_profile_object(domain_name, body=body, request_options=request_options)
        )

    async def list_profile_history_records(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DomainsProfilesHistoryRecordsRequest | DomainsProfilesHistoryRecordsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProfileHistoryRecordsResponse:
        """Returns a list of history records for a specific profile, for a specific domain.

        Args:
            domain_name: The unique name of the domain for which to return profile history records.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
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
            await self._with_raw_response.list_profile_history_records(
                domain_name, next_token=next_token, max_results=max_results, body=body, request_options=request_options
            ),
        )

    async def list_profile_objects(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DomainsProfilesObjectsRequest | DomainsProfilesObjectsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProfileObjectsResponse:
        """Returns a list of objects associated with a profile of a given ProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous call to ListProfileObjects.
            max_results: The maximum number of objects returned per page.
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
            await self._with_raw_response.list_profile_objects(
                domain_name, next_token=next_token, max_results=max_results, body=body, request_options=request_options
            ),
        )

    async def list_rule_based_matches(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRuleBasedMatchesResponse:
        """Returns a set of MatchIds that belong to the given domain.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous ListRuleBasedMatches API call.
            max_results: The maximum number of MatchIds returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_rule_based_matches(
                domain_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def merge_profiles(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesObjectsMergeRequest | DomainsProfilesObjectsMergeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> MergeProfilesResponse:
        """Runs an AWS Lambda job that does the following: All the profileKeys in the ProfileToBeMerged will be moved to
        the main profile. All the objects in the ProfileToBeMerged will be moved to the main profile. All the
        ProfileToBeMerged will be deleted at the end. All the profileKeys in the ProfileIdsToBeMerged will be moved to
        the main profile. Standard fields are merged as follows: Fields are always "union"-ed if there are no conflicts
        in standard fields or attributeKeys. When there are conflicting fields: If no SourceProfileIds entry is
        specified, the main Profile value is always taken. If a SourceProfileIds entry is specified, the specified
        profileId is always taken, even if it is a NULL value. You can use MergeProfiles together with GetMatches, which
        returns potentially matching profiles, or use it with the results of another matching system. After profiles
        have been merged, they cannot be separated (unmerged).

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerException ResourceNotFoundException ThrottlingException
                ``error`` is ``BadRequestException | ProfileResourceNotFoundException | ThrottlingException |
                ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.merge_profiles(domain_name, body=body, request_options=request_options)
        )

    async def put_profile_object(
        self,
        domain_name: str,
        *,
        body: (
            DomainsProfilesObjectsRequestPutProfileObject | DomainsProfilesObjectsRequestPutProfileObjectDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutProfileObjectResponse:
        """Adds additional objects to customer profiles of a given ObjectType. When adding a specific profile object,
        like a Contact Record, an inferred profile can get created if it is not mapped to an existing profile. The
        resulting profile will only have a phone number populated in the standard ProfileObject. Any additional Contact
        Records with the same phone number will be mapped to the same inferred profile. When a ProfileObject is created
        and if a ProfileObjectType already exists for the ProfileObject, it will provide data to a standard profile
        depending on the ProfileObjectType definition. PutProfileObject needs an ObjectType, which can be created using
        PutProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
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
            await self._with_raw_response.put_profile_object(domain_name, body=body, request_options=request_options)
        )

    async def search_profiles(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DomainsProfilesSearchRequest | DomainsProfilesSearchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchProfilesResponse:
        """Searches for profiles within a specific domain using one or more predefined search keys (e.g., _fullName,
        _phone, _email, _account, etc.) and/or custom-defined search keys. A search key is a data type pair that
        consists of a KeyName and Values list. This operation supports searching for profiles with a minimum of 1
        key-value(s) pair and up to 5 key-value(s) pairs using either AND or OR logic.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous SearchProfiles API call.
            max_results: The maximum number of objects returned per page. The default is 20 if this parameter is not
                included in the request.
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
            await self._with_raw_response.search_profiles(
                domain_name, next_token=next_token, max_results=max_results, body=body, request_options=request_options
            ),
        )

    async def update_profile(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesRequestUpdateProfile | DomainsProfilesRequestUpdateProfileDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateProfileResponse:
        """Updates the properties of a profile. The ProfileId is required for updating a customer profile. When calling
        the UpdateProfile API, specifying an empty string value means that any existing value will be removed. Not
        specifying a string value means that any value already there will be kept.

        Args:
            domain_name: The unique name of the domain.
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
            await self._with_raw_response.update_profile(domain_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncProfilesWithRawResponse:
        return self._with_raw_response


class ProfilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_profile_key(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesKeysRequest | DomainsProfilesKeysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AddProfileKeyResponse, AddProfileKeyErrorBody]:
        """Associates a new key value with a specific profile, such as a Contact Record ContactId. A profile object can
        have a single unique key and any number of additional keys that can be used to identify the profile that it
        belongs to.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/keys"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesKeysRequest | DomainsProfilesKeysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AddProfileKeyResponse],
            error_mapper=add_profile_key_error_mapper,
            request_options=request_options,
        )

    def batch_put_profile_object(
        self,
        domain_name: str,
        *,
        body: (
            DomainsProfilesObjectsBatchPutProfileObjectRequest
            | DomainsProfilesObjectsBatchPutProfileObjectRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchPutProfileObjectResponse, BatchPutProfileObjectErrorBody]:
        """Adds multiple profile objects to a domain of a given ObjectType in a single API call. When adding a specific
        profile object, like a Contact Record, an inferred profile can get created if it is not mapped to an existing
        profile. The resulting profile will only have a phone number populated in the standard ProfileObject. Any
        additional Contact Records with the same phone number will be mapped to the same inferred profile. When a
        ProfileObject is created and if a ProfileObjectType already exists for the ProfileObject, it will provide data
        to a standard profile depending on the ProfileObjectType definition. BatchPutProfileObject needs an ObjectType,
        which can be created using PutProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/objects/batch-put-profile-object"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DomainsProfilesObjectsBatchPutProfileObjectRequest
                    | DomainsProfilesObjectsBatchPutProfileObjectRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchPutProfileObjectResponse],
            error_mapper=batch_put_profile_object_error_mapper,
            request_options=request_options,
        )

    def create_profile(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesRequest | DomainsProfilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProfileResponse, CreateProfileErrorBody]:
        """Creates a standard profile. A standard profile represents the following attributes for a customer profile in
        a domain.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesRequest | DomainsProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateProfileResponse],
            error_mapper=create_profile_error_mapper,
            request_options=request_options,
        )

    def delete_profile(
        self,
        domain_name: str,
        *,
        body: CreateProfileResponse | CreateProfileResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteProfileResponse, DeleteProfileErrorBody]:
        """Deletes the standard customer profile and all data pertaining to the profile.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/delete"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateProfileResponse | CreateProfileResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteProfileResponse],
            error_mapper=delete_profile_error_mapper,
            request_options=request_options,
        )

    def delete_profile_key(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesKeysDeleteRequest | DomainsProfilesKeysDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteProfileKeyResponse, DeleteProfileKeyErrorBody]:
        """Removes a searchable key from a customer profile.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/keys/delete"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesKeysDeleteRequest | DomainsProfilesKeysDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteProfileKeyResponse],
            error_mapper=delete_profile_key_error_mapper,
            request_options=request_options,
        )

    def delete_profile_object(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesObjectsDeleteRequest | DomainsProfilesObjectsDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteProfileObjectResponse, DeleteProfileObjectErrorBody]:
        """Removes an object associated with a profile of a given ProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/objects/delete"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesObjectsDeleteRequest | DomainsProfilesObjectsDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteProfileObjectResponse],
            error_mapper=delete_profile_object_error_mapper,
            request_options=request_options,
        )

    def list_profile_history_records(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DomainsProfilesHistoryRecordsRequest | DomainsProfilesHistoryRecordsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProfileHistoryRecordsResponse, ListProfileHistoryRecordsErrorBody]:
        """Returns a list of history records for a specific profile, for a specific domain.

        Args:
            domain_name: The unique name of the domain for which to return profile history records.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/history-records"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesHistoryRecordsRequest | DomainsProfilesHistoryRecordsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProfileHistoryRecordsResponse],
            error_mapper=list_profile_history_records_error_mapper,
            request_options=request_options,
        )

    def list_profile_objects(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DomainsProfilesObjectsRequest | DomainsProfilesObjectsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProfileObjectsResponse, ListProfileObjectsErrorBody]:
        """Returns a list of objects associated with a profile of a given ProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous call to ListProfileObjects.
            max_results: The maximum number of objects returned per page.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/objects"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesObjectsRequest | DomainsProfilesObjectsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProfileObjectsResponse],
            error_mapper=list_profile_objects_error_mapper,
            request_options=request_options,
        )

    def list_rule_based_matches(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRuleBasedMatchesResponse, ListRuleBasedMatchesErrorBody]:
        """Returns a set of MatchIds that belong to the given domain.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous ListRuleBasedMatches API call.
            max_results: The maximum number of MatchIds returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/ruleBasedMatches"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRuleBasedMatchesResponse],
            error_mapper=list_rule_based_matches_error_mapper,
            request_options=request_options,
        )

    def merge_profiles(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesObjectsMergeRequest | DomainsProfilesObjectsMergeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[MergeProfilesResponse, MergeProfilesErrorBody]:
        """Runs an AWS Lambda job that does the following: All the profileKeys in the ProfileToBeMerged will be moved to
        the main profile. All the objects in the ProfileToBeMerged will be moved to the main profile. All the
        ProfileToBeMerged will be deleted at the end. All the profileKeys in the ProfileIdsToBeMerged will be moved to
        the main profile. Standard fields are merged as follows: Fields are always "union"-ed if there are no conflicts
        in standard fields or attributeKeys. When there are conflicting fields: If no SourceProfileIds entry is
        specified, the main Profile value is always taken. If a SourceProfileIds entry is specified, the specified
        profileId is always taken, even if it is a NULL value. You can use MergeProfiles together with GetMatches, which
        returns potentially matching profiles, or use it with the results of another matching system. After profiles
        have been merged, they cannot be separated (unmerged).

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/objects/merge"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesObjectsMergeRequest | DomainsProfilesObjectsMergeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[MergeProfilesResponse],
            error_mapper=merge_profiles_error_mapper,
            request_options=request_options,
        )

    def put_profile_object(
        self,
        domain_name: str,
        *,
        body: (
            DomainsProfilesObjectsRequestPutProfileObject | DomainsProfilesObjectsRequestPutProfileObjectDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutProfileObjectResponse, PutProfileObjectErrorBody]:
        """Adds additional objects to customer profiles of a given ObjectType. When adding a specific profile object,
        like a Contact Record, an inferred profile can get created if it is not mapped to an existing profile. The
        resulting profile will only have a phone number populated in the standard ProfileObject. Any additional Contact
        Records with the same phone number will be mapped to the same inferred profile. When a ProfileObject is created
        and if a ProfileObjectType already exists for the ProfileObject, it will provide data to a standard profile
        depending on the ProfileObjectType definition. PutProfileObject needs an ObjectType, which can be created using
        PutProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/objects"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DomainsProfilesObjectsRequestPutProfileObject | DomainsProfilesObjectsRequestPutProfileObjectDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutProfileObjectResponse],
            error_mapper=put_profile_object_error_mapper,
            request_options=request_options,
        )

    def search_profiles(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DomainsProfilesSearchRequest | DomainsProfilesSearchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchProfilesResponse, SearchProfilesErrorBody]:
        """Searches for profiles within a specific domain using one or more predefined search keys (e.g., _fullName,
        _phone, _email, _account, etc.) and/or custom-defined search keys. A search key is a data type pair that
        consists of a KeyName and Values list. This operation supports searching for profiles with a minimum of 1
        key-value(s) pair and up to 5 key-value(s) pairs using either AND or OR logic.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous SearchProfiles API call.
            max_results: The maximum number of objects returned per page. The default is 20 if this parameter is not
                included in the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/search"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesSearchRequest | DomainsProfilesSearchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchProfilesResponse],
            error_mapper=search_profiles_error_mapper,
            request_options=request_options,
        )

    def update_profile(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesRequestUpdateProfile | DomainsProfilesRequestUpdateProfileDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProfileResponse, UpdateProfileErrorBody]:
        """Updates the properties of a profile. The ProfileId is required for updating a customer profile. When calling
        the UpdateProfile API, specifying an empty string value means that any existing value will be removed. Not
        specifying a string value means that any value already there will be kept.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/profiles"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesRequestUpdateProfile | DomainsProfilesRequestUpdateProfileDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateProfileResponse],
            error_mapper=update_profile_error_mapper,
            request_options=request_options,
        )


class AsyncProfilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_profile_key(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesKeysRequest | DomainsProfilesKeysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AddProfileKeyResponse, AddProfileKeyErrorBody]:
        """Associates a new key value with a specific profile, such as a Contact Record ContactId. A profile object can
        have a single unique key and any number of additional keys that can be used to identify the profile that it
        belongs to.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/keys"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesKeysRequest | DomainsProfilesKeysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AddProfileKeyResponse],
            error_mapper=add_profile_key_error_mapper,
            request_options=request_options,
        )

    async def batch_put_profile_object(
        self,
        domain_name: str,
        *,
        body: (
            DomainsProfilesObjectsBatchPutProfileObjectRequest
            | DomainsProfilesObjectsBatchPutProfileObjectRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchPutProfileObjectResponse, BatchPutProfileObjectErrorBody]:
        """Adds multiple profile objects to a domain of a given ObjectType in a single API call. When adding a specific
        profile object, like a Contact Record, an inferred profile can get created if it is not mapped to an existing
        profile. The resulting profile will only have a phone number populated in the standard ProfileObject. Any
        additional Contact Records with the same phone number will be mapped to the same inferred profile. When a
        ProfileObject is created and if a ProfileObjectType already exists for the ProfileObject, it will provide data
        to a standard profile depending on the ProfileObjectType definition. BatchPutProfileObject needs an ObjectType,
        which can be created using PutProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/objects/batch-put-profile-object"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DomainsProfilesObjectsBatchPutProfileObjectRequest
                    | DomainsProfilesObjectsBatchPutProfileObjectRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchPutProfileObjectResponse],
            error_mapper=batch_put_profile_object_error_mapper,
            request_options=request_options,
        )

    async def create_profile(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesRequest | DomainsProfilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateProfileResponse, CreateProfileErrorBody]:
        """Creates a standard profile. A standard profile represents the following attributes for a customer profile in
        a domain.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesRequest | DomainsProfilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateProfileResponse],
            error_mapper=create_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_profile(
        self,
        domain_name: str,
        *,
        body: CreateProfileResponse | CreateProfileResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteProfileResponse, DeleteProfileErrorBody]:
        """Deletes the standard customer profile and all data pertaining to the profile.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/delete"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateProfileResponse | CreateProfileResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteProfileResponse],
            error_mapper=delete_profile_error_mapper,
            request_options=request_options,
        )

    async def delete_profile_key(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesKeysDeleteRequest | DomainsProfilesKeysDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteProfileKeyResponse, DeleteProfileKeyErrorBody]:
        """Removes a searchable key from a customer profile.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/keys/delete"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesKeysDeleteRequest | DomainsProfilesKeysDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteProfileKeyResponse],
            error_mapper=delete_profile_key_error_mapper,
            request_options=request_options,
        )

    async def delete_profile_object(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesObjectsDeleteRequest | DomainsProfilesObjectsDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteProfileObjectResponse, DeleteProfileObjectErrorBody]:
        """Removes an object associated with a profile of a given ProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/objects/delete"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesObjectsDeleteRequest | DomainsProfilesObjectsDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteProfileObjectResponse],
            error_mapper=delete_profile_object_error_mapper,
            request_options=request_options,
        )

    async def list_profile_history_records(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DomainsProfilesHistoryRecordsRequest | DomainsProfilesHistoryRecordsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProfileHistoryRecordsResponse, ListProfileHistoryRecordsErrorBody]:
        """Returns a list of history records for a specific profile, for a specific domain.

        Args:
            domain_name: The unique name of the domain for which to return profile history records.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/history-records"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesHistoryRecordsRequest | DomainsProfilesHistoryRecordsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProfileHistoryRecordsResponse],
            error_mapper=list_profile_history_records_error_mapper,
            request_options=request_options,
        )

    async def list_profile_objects(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DomainsProfilesObjectsRequest | DomainsProfilesObjectsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProfileObjectsResponse, ListProfileObjectsErrorBody]:
        """Returns a list of objects associated with a profile of a given ProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous call to ListProfileObjects.
            max_results: The maximum number of objects returned per page.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/objects"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesObjectsRequest | DomainsProfilesObjectsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProfileObjectsResponse],
            error_mapper=list_profile_objects_error_mapper,
            request_options=request_options,
        )

    async def list_rule_based_matches(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRuleBasedMatchesResponse, ListRuleBasedMatchesErrorBody]:
        """Returns a set of MatchIds that belong to the given domain.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous ListRuleBasedMatches API call.
            max_results: The maximum number of MatchIds returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/ruleBasedMatches"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRuleBasedMatchesResponse],
            error_mapper=list_rule_based_matches_error_mapper,
            request_options=request_options,
        )

    async def merge_profiles(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesObjectsMergeRequest | DomainsProfilesObjectsMergeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[MergeProfilesResponse, MergeProfilesErrorBody]:
        """Runs an AWS Lambda job that does the following: All the profileKeys in the ProfileToBeMerged will be moved to
        the main profile. All the objects in the ProfileToBeMerged will be moved to the main profile. All the
        ProfileToBeMerged will be deleted at the end. All the profileKeys in the ProfileIdsToBeMerged will be moved to
        the main profile. Standard fields are merged as follows: Fields are always "union"-ed if there are no conflicts
        in standard fields or attributeKeys. When there are conflicting fields: If no SourceProfileIds entry is
        specified, the main Profile value is always taken. If a SourceProfileIds entry is specified, the specified
        profileId is always taken, even if it is a NULL value. You can use MergeProfiles together with GetMatches, which
        returns potentially matching profiles, or use it with the results of another matching system. After profiles
        have been merged, they cannot be separated (unmerged).

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/objects/merge"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesObjectsMergeRequest | DomainsProfilesObjectsMergeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[MergeProfilesResponse],
            error_mapper=merge_profiles_error_mapper,
            request_options=request_options,
        )

    async def put_profile_object(
        self,
        domain_name: str,
        *,
        body: (
            DomainsProfilesObjectsRequestPutProfileObject | DomainsProfilesObjectsRequestPutProfileObjectDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutProfileObjectResponse, PutProfileObjectErrorBody]:
        """Adds additional objects to customer profiles of a given ObjectType. When adding a specific profile object,
        like a Contact Record, an inferred profile can get created if it is not mapped to an existing profile. The
        resulting profile will only have a phone number populated in the standard ProfileObject. Any additional Contact
        Records with the same phone number will be mapped to the same inferred profile. When a ProfileObject is created
        and if a ProfileObjectType already exists for the ProfileObject, it will provide data to a standard profile
        depending on the ProfileObjectType definition. PutProfileObject needs an ObjectType, which can be created using
        PutProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/objects"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DomainsProfilesObjectsRequestPutProfileObject | DomainsProfilesObjectsRequestPutProfileObjectDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutProfileObjectResponse],
            error_mapper=put_profile_object_error_mapper,
            request_options=request_options,
        )

    async def search_profiles(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DomainsProfilesSearchRequest | DomainsProfilesSearchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchProfilesResponse, SearchProfilesErrorBody]:
        """Searches for profiles within a specific domain using one or more predefined search keys (e.g., _fullName,
        _phone, _email, _account, etc.) and/or custom-defined search keys. A search key is a data type pair that
        consists of a KeyName and Values list. This operation supports searching for profiles with a minimum of 1
        key-value(s) pair and up to 5 key-value(s) pairs using either AND or OR logic.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous SearchProfiles API call.
            max_results: The maximum number of objects returned per page. The default is 20 if this parameter is not
                included in the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/profiles/search"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesSearchRequest | DomainsProfilesSearchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchProfilesResponse],
            error_mapper=search_profiles_error_mapper,
            request_options=request_options,
        )

    async def update_profile(
        self,
        domain_name: str,
        *,
        body: DomainsProfilesRequestUpdateProfile | DomainsProfilesRequestUpdateProfileDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateProfileResponse, UpdateProfileErrorBody]:
        """Updates the properties of a profile. The ProfileId is required for updating a customer profile. When calling
        the UpdateProfile API, specifying an empty string value means that any existing value will be removed. Not
        specifying a string value means that any value already there will be kept.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/profiles"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsProfilesRequestUpdateProfile | DomainsProfilesRequestUpdateProfileDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateProfileResponse],
            error_mapper=update_profile_error_mapper,
            request_options=request_options,
        )
