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
    from .combined_payment_period_enum import CombinedPaymentPeriodEnum
    from .promotional_shipping_rule_type import PromotionalShippingRuleType

@dataclass
class UpdatePromotionalShippingRuleRequest(AdditionalDataHolder, Parsable):
    """
    This type defines a request to update a promotional shipping rule.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container specifies the duration within which multiple unpaid orders may be combined into a single invoice.<br><br>One of the values in <a href="/develop/api/sell/account_api_v2#sell-account_api_v2-combined_shipping_rules-getcombinedshippingrules.getcombinedshippingrulesresponse.combinedduration" target="_blank">CombinedPaymentPeriodEnum</a> must be used in this field.
    combined_duration: Optional[CombinedPaymentPeriodEnum] = None
    # This container specifies the promotional shipping rule that offers discounts or free-shipping options based on defined order thresholds, item counts, or marketplace conditions.
    promotional_shipping_rule: Optional[PromotionalShippingRuleType] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdatePromotionalShippingRuleRequest:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdatePromotionalShippingRuleRequest
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdatePromotionalShippingRuleRequest()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .combined_payment_period_enum import CombinedPaymentPeriodEnum
        from .promotional_shipping_rule_type import PromotionalShippingRuleType

        from .combined_payment_period_enum import CombinedPaymentPeriodEnum
        from .promotional_shipping_rule_type import PromotionalShippingRuleType

        fields: dict[str, Callable[[Any], None]] = {
            "combinedDuration": lambda n : setattr(self, 'combined_duration', n.get_enum_value(CombinedPaymentPeriodEnum)),
            "promotionalShippingRule": lambda n : setattr(self, 'promotional_shipping_rule', n.get_object_value(PromotionalShippingRuleType)),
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
        writer.write_enum_value("combinedDuration", self.combined_duration)
        writer.write_object_value("promotionalShippingRule", self.promotional_shipping_rule)
        writer.write_additional_data_value(self.additional_data)
    

