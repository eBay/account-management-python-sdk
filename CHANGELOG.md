# ChangeLog

## 0.3.1 (12/15/2026)

### Changed

- GraphQL client methods pass variables to the generated ariadne-codegen client by keyword, in that client's parameter order. Method signatures are unchanged.

## 0.3.0 (12/14/2026)

### Breaking changes

- Removed the `user` operation from `EBayGraphQLClient`. It moved to the Other APIs SDK (`ebay-other-apis-python-sdk` 1.1.0) as `OtherApisClient.graphql.user`.

### Changed

- Refreshed the GraphQL schema from the latest definitions. Generated GraphQL types change only in documentation.

## 0.2.0 (11/26/2026)

### Breaking changes

- Removed the `http_allowed_hosts` argument of `AccountManagementConfiguration`. Plain `http` is now accepted only for loopback hosts (`127.0.0.1`, `::1` or `localhost`) that are in `allowed_hosts`; add the host there instead.

### Security

- The Kiota auth provider no longer returns the access token for an untrusted URL. The GraphQL clients raise `ValueError` instead of sending the token when `graphql_base_url` is not trusted, including after it was changed or a host was removed from `allowed_hosts`.

### Added

- `AccountManagementConfiguration.is_trusted_url(url)` and `LOOPBACK_HOSTS` in `ebay_account_management.configuration`. A URL is trusted when its host is in `allowed_hosts` and it uses `https`, or `http` on a loopback host.

### Changed

- Updated the `account-v1` OpenAPI document to the latest definitions.
- Updated the GraphQL schema to the latest definitions.
- `get_allowed_hosts()` returns hosts lowercased and without IPv6 brackets, so `[::1]` and `::1` match.
- A rejected base URL now says whether the scheme or the host is not trusted.
