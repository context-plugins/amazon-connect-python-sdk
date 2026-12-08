<!-- Generated file — do not edit; regenerated with the SDK. -->

# SegmentStreams — operations

Accessor: `client.segment_streams` · Source: `amazon_connect/apis/segment_streams.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.segment_streams.associate_stream_for_segments

- **Route**: `POST /domains/{DomainName}/segment-streams`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def associate_stream_for_segments(domain_name: str, *, body: DomainsSegmentStreamsRequest | DomainsSegmentStreamsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateStreamForSegmentsErrorBody]`
- **Error**: `AssociateStreamForSegmentsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DomainsSegmentStreamsRequest` | `amazon_connect/models/domains_segment_streams_request.py` |
| `DomainsSegmentStreamsRequestDict` | `amazon_connect/models/domains_segment_streams_request.py` |
| `AssociateStreamForSegmentsErrorBody` | `amazon_connect/errors/associate_stream_for_segments_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.segment_streams.disassociate_stream_for_segments

- **Route**: `DELETE /domains/{DomainName}/segment-streams`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def disassociate_stream_for_segments(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `DisassociateStreamForSegmentsResponse`
- **Returns (raw)**: `ApiResult[DisassociateStreamForSegmentsResponse, DisassociateStreamForSegmentsErrorBody]`
- **Error**: `DisassociateStreamForSegmentsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateStreamForSegmentsResponse` | `amazon_connect/models/disassociate_stream_for_segments_response.py` |
| `DisassociateStreamForSegmentsErrorBody` | `amazon_connect/errors/disassociate_stream_for_segments_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

### client.segment_streams.get_stream_for_segments

- **Route**: `GET /domains/{DomainName}/segment-streams`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_stream_for_segments(domain_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain_name`
- **Params**: `domain_name` — path `DomainName`
- **Returns (parsed)**: `GetStreamForSegmentsResponse`
- **Returns (raw)**: `ApiResult[GetStreamForSegmentsResponse, GetStreamForSegmentsErrorBody]`
- **Error**: `GetStreamForSegmentsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ProfileResourceNotFoundException` [404] · `ThrottlingException` [429] · `ProfileInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetStreamForSegmentsResponse` | `amazon_connect/models/get_stream_for_segments_response.py` |
| `GetStreamForSegmentsErrorBody` | `amazon_connect/errors/get_stream_for_segments_error.py` |
| `BadRequestException` | `amazon_connect/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_connect/models/access_denied_exception.py` |
| `ProfileResourceNotFoundException` | `amazon_connect/models/profile_resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_connect/models/throttling_exception.py` |
| `ProfileInternalServerException` | `amazon_connect/models/profile_internal_server_exception.py` |

