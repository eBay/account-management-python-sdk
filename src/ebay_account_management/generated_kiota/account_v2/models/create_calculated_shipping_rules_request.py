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
    from .calculated_handling_rule_type import CalculatedHandlingRuleType
    from .calculated_shipping_rule_type import CalculatedShippingRuleType
    from .combined_payment_period_enum import CombinedPaymentPeriodEnum

@dataclass
class CreateCalculatedShippingRulesRequest(AdditionalDataHolder, Parsable):
    """
    This type defines the structure of a request to create calculated shipping rules, including handling, duration, and rule type details.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container defines the calculated handling fee rules applied to combined orders, specifying how handling costs are determined or discounted <br><br>based on combined-shipping parameters.
    calculated_handling_rule: Optional[CalculatedHandlingRuleType] = None
    # This container defines the calculated shipping rule applied to combined orders, detailing how shipping discounts or costs are computed <br><br>based on item count, total weight, or order value.
    calculated_shipping_rule: Optional[CalculatedShippingRuleType] = None
    # This enumerated value specifies the time window during which multiple unpaid orders can be combined into a single payment or invoice, represented by using one of the values in <a href="/develop/api/sell/account_api_v2#sell-account_api_v2-combined_shipping_rules-getcombinedshippingrules.getcombinedshippingrulesresponse.combinedduration" target="_blank">CombinedPaymentPeriodEnum</a>.
    combined_duration: Optional[CombinedPaymentPeriodEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateCalculatedShippingRulesRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateCalculatedShippingRulesRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateCalculatedShippingRulesRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .calculated_handling_rule_type import CalculatedHandlingRuleType
        from .calculated_shipping_rule_type import CalculatedShippingRuleType
        from .combined_payment_period_enum import CombinedPaymentPeriodEnum

        from .calculated_handling_rule_type import CalculatedHandlingRuleType
        from .calculated_shipping_rule_type import CalculatedShippingRuleType
        from .combined_payment_period_enum import CombinedPaymentPeriodEnum

        fields: dict[str, Callable[[Any], None]] = {
            "calculatedHandlingRule": lambda n : setattr(self, 'calculated_handling_rule', n.get_object_value(CalculatedHandlingRuleType)),
            "calculatedShippingRule": lambda n : setattr(self, 'calculated_shipping_rule', n.get_object_value(CalculatedShippingRuleType)),
            "combinedDuration": lambda n : setattr(self, 'combined_duration', n.get_enum_value(CombinedPaymentPeriodEnum)),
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
        writer.write_object_value("calculatedHandlingRule", self.calculated_handling_rule)
        writer.write_object_value("calculatedShippingRule", self.calculated_shipping_rule)
        writer.write_enum_value("combinedDuration", self.combined_duration)
        writer.write_additional_data_value(self.additional_data)
    

