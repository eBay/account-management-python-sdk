# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from enum import Enum

class TransactionTypeEnum(str, Enum):
    SALE = "SALE",
    REFUND = "REFUND",
    CREDIT = "CREDIT",
    DISPUTE = "DISPUTE",
    SHIPPING_LABEL = "SHIPPING_LABEL",
    TRANSFER = "TRANSFER",
    NON_SALE_CHARGE = "NON_SALE_CHARGE",
    ADJUSTMENT = "ADJUSTMENT",
    WITHDRAWAL = "WITHDRAWAL",
    LOAN_REPAYMENT = "LOAN_REPAYMENT",
    PURCHASE = "PURCHASE",

