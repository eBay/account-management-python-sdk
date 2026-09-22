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

class CombinedShippingRuleTypeEnum(str, Enum):
    COMBINED_ITEM_WEIGHT = "COMBINED_ITEM_WEIGHT",
    EACH_ADDITIONAL_AMOUNT = "EACH_ADDITIONAL_AMOUNT",
    EACH_ADDITIONAL_AMOUNT_OFF = "EACH_ADDITIONAL_AMOUNT_OFF",
    EACH_ADDITIONAL_PERCENT_OFF = "EACH_ADDITIONAL_PERCENT_OFF",
    INDIVIDUAL_ITEM_WEIGHT = "INDIVIDUAL_ITEM_WEIGHT",
    MAXIMUM_SHIPPING_COST_PER_ORDER = "MAXIMUM_SHIPPING_COST_PER_ORDER",
    SHIPPING_COST_X_FOR_AMOUNT_Y = "SHIPPING_COST_X_FOR_AMOUNT_Y",
    SHIPPING_COST_X_FOR_ITEM_COUNT_N = "SHIPPING_COST_X_FOR_ITEM_COUNT_N",
    WEIGHT_OFF = "WEIGHT_OFF",

