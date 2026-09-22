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
    from .measure_type import MeasureType

@dataclass
class CombinedShippingRule(AdditionalDataHolder, Parsable):
    """
    This container defines a discount profile schema for combined shipping, including rule IDs, names, and applicable weight or amount reductions.<br><br><span class="tablenote"><b>Note:</b> This field is not applicable for the create rule use case.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field represents the unique identifier for the combined-shipping discount profile, <br><br>used to reference or update a specific rule configuration.
    combined_shipping_rule_id: Optional[str] = None
    # This field specifies the unique name identifying the combined shipping discount profile within the seller’s account. This name is configured by the seller and can have a maximum of XX characters.
    combined_shipping_rule_name: Optional[str] = None
    # This containter defines the additional monetary charge applied for each extra item when multiple items are shipped together.
    each_additional_amount: Optional[Amount] = None
    # This container defines the fixed discount amount deducted from the total shipping cost for each additional item.
    each_additional_amount_off_shipping_cost: Optional[Amount] = None
    # This integer specifies the percentage discount applied to the total shipping cost for each additional item in the combined order.
    each_additional_percent_off_shipping_cost: Optional[float] = None
    # This field specifies the unique ID that links this combined-shipping rule to another related rule in the seller’s account.
    mapped_combined_shipping_rule_id: Optional[str] = None
    # This container specifies the total weight reduction applied when combining multiple items into one shipment.
    weight_off_total_weight: Optional[MeasureType] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CombinedShippingRule:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CombinedShippingRule
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CombinedShippingRule()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .measure_type import MeasureType

        from .amount import Amount
        from .measure_type import MeasureType

        fields: dict[str, Callable[[Any], None]] = {
            "combinedShippingRuleId": lambda n : setattr(self, 'combined_shipping_rule_id', n.get_str_value()),
            "combinedShippingRuleName": lambda n : setattr(self, 'combined_shipping_rule_name', n.get_str_value()),
            "eachAdditionalAmount": lambda n : setattr(self, 'each_additional_amount', n.get_object_value(Amount)),
            "eachAdditionalAmountOffShippingCost": lambda n : setattr(self, 'each_additional_amount_off_shipping_cost', n.get_object_value(Amount)),
            "eachAdditionalPercentOffShippingCost": lambda n : setattr(self, 'each_additional_percent_off_shipping_cost', n.get_float_value()),
            "mappedCombinedShippingRuleId": lambda n : setattr(self, 'mapped_combined_shipping_rule_id', n.get_str_value()),
            "weightOffTotalWeight": lambda n : setattr(self, 'weight_off_total_weight', n.get_object_value(MeasureType)),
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
        writer.write_str_value("combinedShippingRuleId", self.combined_shipping_rule_id)
        writer.write_str_value("combinedShippingRuleName", self.combined_shipping_rule_name)
        writer.write_object_value("eachAdditionalAmount", self.each_additional_amount)
        writer.write_object_value("eachAdditionalAmountOffShippingCost", self.each_additional_amount_off_shipping_cost)
        writer.write_float_value("eachAdditionalPercentOffShippingCost", self.each_additional_percent_off_shipping_cost)
        writer.write_str_value("mappedCombinedShippingRuleId", self.mapped_combined_shipping_rule_id)
        writer.write_object_value("weightOffTotalWeight", self.weight_off_total_weight)
        writer.write_additional_data_value(self.additional_data)
    

