# Account Management Python SDK

Python client for the eBay Sell Account and Finances APIs, including GraphQL operations used by the account pilot.

## Requirements

- Python 3.9 or later
- An eBay user access token for the APIs you call

## Installation

Install from [PyPI](https://pypi.org/project/ebay-account-management-python-sdk/):

```bash
pip install ebay-account-management-python-sdk
```

## Usage

```python
from ebay_account_management import AccountManagementClient, AccountManagementConfiguration

config = AccountManagementConfiguration()
config.set_access_token("<user access token>")
client = AccountManagementClient(config)
```

The facade exposes `client.account_v1`, `client.account_v2`, `client.finances`, `client.graphql`. Pass the token at runtime. Do not commit it.

## Support

Questions and defects can be reported through this repository's issue tracker.

## License

This project is licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE).
