# Wave 56A — Mendeley API Authentication Gate
Date: 2026-12-09

## Finding
The official Mendeley Data API documentation describes OAuth2 authorization for API operations. Public dataset visibility does not mean the documented API endpoints are unauthenticated. The previous Wave 56 utility draft did not account for this correctly.

Official documentation:
- https://data.mendeley.com/api/docs/
- https://dev.mendeley.com/methods/
- https://dev.mendeley.com/code/datasets_quick_start_guides.html

The documented public-dataset endpoints include:
- GET /datasets/{id}?version={version}
- GET /datasets/publics/{id}/files?version={version}
- GET /datasets/{id}/zip?version={version}

The API documentation identifies OAuth2 authorization and the public-dataset Accept media type. The exact file manifest and ZIP metadata must be retrieved with a valid, authorized token; do not guess a download URL or bypass authentication.

## Implementation correction
Updated tools/data_intake/mendeley_public_dataset_preflight.py:
- Requires MENDELEY_ACCESS_TOKEN from the runtime environment.
- Does not print or persist the token.
- Uses the documented public dataset Accept media type and Bearer authorization header.
- Calls the documented public file-list endpoint and ZIP metadata endpoint.
- Stops on 401/403, incomplete ZIP status, missing size/URL, size limit, or checksum mismatch.
- Metadata-only by default; --download is explicit and quarantine-only.
- Does not extract archives, upload binaries, train models, or call cloud services.

## Credential boundary
No token was supplied, requested, stored, or committed. The script has not been executed against the live API. The utility remains NOT YET VERIFIED. A valid OAuth2 token must be supplied by the account holder through a secure runtime environment; never paste it into chat or commit it to GitHub.

## Status
- API authentication requirement: DOCUMENTED.
- Utility corrected: IMPLEMENTED.
- Live API metadata call: NOT RUN — no credential available.
- Archive URL / size / manifest: NOT RETRIEVED.
- Binary download / scan / training / validation: NOT DONE.

## Next step
When a valid token is securely available in the execution environment, run metadata-only preflight for dataset px5p6zdk6k version 3. Review returned file names, archive size, and SHA-256 before considering an explicit quarantine download.
