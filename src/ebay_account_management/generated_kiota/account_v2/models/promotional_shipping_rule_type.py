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

from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .amount import Amount
    from .combined_shipping_rule_type_enum import CombinedShippingRuleTypeEnum

@dataclass
class PromotionalShippingRuleType(AdditionalDataHolder, Parsable):
    """
    This type is used to represent a promotional shipping rule set up by the seller on an eBay marketplace.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field specifies the type of combined-shipping rule applied, such as flat-rate or cost-based, as defined in the <a href="/develop/api/sell/account_api_v2#sell-account_api_v2-combined_shipping_rules-getcombinedshippingrules.flatshippingruletype.combinedshippingruletype" target="_blank">CombinedShippingRuleTypeEnum</a>.
    combined_shipping_rule_type: Optional[CombinedShippingRuleTypeEnum] = None
    # This integer indicates the quantity of items that must be purchased by the buyer in order for that buyer to qualify for the promotional discount.
    item_count: Optional[int] = None
    # This container specifies the minimum order amount required to qualify for the associated discount or promotional rule.
    order_amount: Optional[Amount] = None
    # This container represents the total shipping cost or discounted shipping charge for the combined order.
    shipping_cost: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PromotionalShippingRuleType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PromotionalShippingRuleType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PromotionalShippingRuleType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .combined_shipping_rule_type_enum import CombinedShippingRuleTypeEnum

        from .amount import Amount
        from .combined_shipping_rule_type_enum import CombinedShippingRuleTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "combinedShippingRuleType": lambda n : setattr(self, 'combined_shipping_rule_type', n.get_enum_value(CombinedShippingRuleTypeEnum)),
            "itemCount": lambda n : setattr(self, 'item_count', n.get_int_value()),
            "orderAmount": lambda n : setattr(self, 'order_amount', n.get_object_value(Amount)),
            "shippingCost": lambda n : setattr(self, 'shipping_cost', n.get_object_value(Amount)),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_enum_value("combinedShippingRuleType", self.combined_shipping_rule_type)
        writer.write_int_value("itemCount", self.item_count)
        writer.write_object_value("orderAmount", self.order_amount)
        writer.write_object_value("shippingCost", self.shipping_cost)
        writer.write_additional_data_value(self.additional_data)
    

