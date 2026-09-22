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
    from .shipping_cost_type_enum import ShippingCostTypeEnum
    from .shipping_option_type_enum import ShippingOptionTypeEnum
    from .shipping_service import ShippingService

@dataclass
class ShippingOption(AdditionalDataHolder, Parsable):
    """
    This type is used by the <b>shippingOptions</b> array, which is used to provide detailed information on the domestic and international shipping options available for the policy. A separate <b>ShippingOption</b> object covers domestic shipping service options and international shipping service options (if the seller ships to international locations).
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This enumerated type defines the shipping cost models. | - **CALCULATED**: This value indicates that calculated shipping is used by the seller. With calculated shipping, the shipping cost varies according to the shipping location and the size and weight of the package. - **FLAT_RATE**: This value indicates that flat-rate shipping is used by the seller. With flat-rate shipping, the shipping cost will be the same for all buyers, or buyers within a specified region if the seller uses shipping rate tables. - **NOT_SPECIFIED**: This value indicates that the shipping cost type has not been specified.
    cost_type: Optional[ShippingCostTypeEnum] = None
    # A complex type that describes the value of a monetary amount as represented by a global currency. When passing in an amount in a request payload, both <b>currency</b> and <b>value</b> fields are required, and both fields are also always returned for an amount in a response field.
    insurance_fee: Optional[Amount] = None
    # This field has been deprecated. <br><br>Shipping insurance is offered only via a shipping carrier's shipping services and is no longer available via eBay shipping policies.
    insurance_offered: Optional[bool] = None
    # This enumerated type defines whether the corresponding shipping service options are domestic or international shipping service options. a region that is either domestic (within the country from where the item is listed or shipped) or international (a country outside the country from where the item is listed or shipped). | - **DOMESTIC**: This value indicates that the corresponding shipping service options are domestic shipping service options. - **INTERNATIONAL**: This value indicates that the corresponding shipping service options are international shipping service options.
    option_type: Optional[ShippingOptionTypeEnum] = None
    # A complex type that describes the value of a monetary amount as represented by a global currency. When passing in an amount in a request payload, both <b>currency</b> and <b>value</b> fields are required, and both fields are also always returned for an amount in a response field.
    package_handling_cost: Optional[Amount] = None
    # This field is used if the seller wants to associate a domestic or international shipping rate table to the fulfillment business policy. The <a href="/develop/api/sell/account_api_v1#sell-account_api_v1-rate_table-getratetables">getRateTables</a> method can be used to retrieve shipping rate table IDs.<br><br>With domestic and international shipping rate tables, the seller can set different shipping costs based on shipping regions and shipping speed/level of service (one-day, expedited, standard, economy). There are also options to add additional per-weight and handling charges.<br><br>Sellers need to be careful that shipping rate tables match the corresponding shipping service options. In other words, a domestic shipping rate table must not be specified in the same container where international shipping service options are being specified, and vice versa, and the shipping speed/level of service of the provided shipping service options should match the shipping speed/level of service options that are defined in the shipping rate tables. <br><br>For example, if the corresponding shipping rate table defines costs for one-day shipping services, there should be at least one one-day shipping service option specified under the <b>shippingServices</b> array.<br><br>This field is returned if set.
    rate_table_id: Optional[str] = None
    # This field is the unique identifier of a seller's domestic or international shipping discount profile. If a buyer satisfies the requirements of the discount rule, this buyer will receive a shipping discount for the order. <br><br>The seller can create and manage shipping discount profiles using (Get/Set) <b>ShippingDiscountProfiles</b> calls in the <b>Trading API</b> or through the <b>Shipping Preferences</b> in <b>My eBay</b>.
    shipping_discount_profile_id: Optional[str] = None
    # This boolean indicates whether or not the seller has set up a promotional shipping discount that will be available to buyers who satisfy the requirements of the shipping discount rule. <br><br>The seller can create and manage shipping promotional discounts using (Get/Set) <b>ShippingDiscountProfiles</b> calls in the <b>Trading API</b> or through the <b>Shipping Preferences</b> in <b>My eBay</b>.
    shipping_promotion_offered: Optional[bool] = None
    # This array consists of the domestic or international shipping services options that are defined for the policy. The shipping service options defined under this array should match what is set in the corresponding <b>shippingOptions.optionType</b> field (which controls whether domestic or international shipping service options are being defined). If a shipping rate table is being used, the specified shipping service options should also match the shipping rate table settings (domestic or international, shipping speed/level of service, etc.) <br><br>Sellers can specify up to four domestic shipping services and up to five international shipping service options by using separate <b>shippingService</b> containers for each. If the seller is using the Global Shipping Program as an international option, only a total of four international shipping service options (including GSP) can be offered. <br><br> See <a href="/api-docs/sell/static/seller-accounts/ht_shipping-setting-shipping-carrier-and-service-values.html" target="_blank">How to set up shipping carrier and shipping service values</a>. <br><br>To use the eBay standard envelope service (eSE), see <a href="/api-docs/sell/static/seller-accounts/using-the-ebay-standard-envelope-service.html" target="_blank">Using eBay standard envelope (eSE) service</a>.<br><br>This array is conditionally required if the seller is offering one or more domestic and/or international shipping service options.
    shipping_services: Optional[list[ShippingService]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ShippingOption:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ShippingOption
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ShippingOption()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .shipping_cost_type_enum import ShippingCostTypeEnum
        from .shipping_option_type_enum import ShippingOptionTypeEnum
        from .shipping_service import ShippingService

        from .amount import Amount
        from .shipping_cost_type_enum import ShippingCostTypeEnum
        from .shipping_option_type_enum import ShippingOptionTypeEnum
        from .shipping_service import ShippingService

        fields: dict[str, Callable[[Any], None]] = {
            "costType": lambda n : setattr(self, 'cost_type', n.get_enum_value(ShippingCostTypeEnum)),
            "insuranceFee": lambda n : setattr(self, 'insurance_fee', n.get_object_value(Amount)),
            "insuranceOffered": lambda n : setattr(self, 'insurance_offered', n.get_bool_value()),
            "optionType": lambda n : setattr(self, 'option_type', n.get_enum_value(ShippingOptionTypeEnum)),
            "packageHandlingCost": lambda n : setattr(self, 'package_handling_cost', n.get_object_value(Amount)),
            "rateTableId": lambda n : setattr(self, 'rate_table_id', n.get_str_value()),
            "shippingDiscountProfileId": lambda n : setattr(self, 'shipping_discount_profile_id', n.get_str_value()),
            "shippingPromotionOffered": lambda n : setattr(self, 'shipping_promotion_offered', n.get_bool_value()),
            "shippingServices": lambda n : setattr(self, 'shipping_services', n.get_collection_of_object_values(ShippingService)),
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
        writer.write_enum_value("costType", self.cost_type)
        writer.write_object_value("insuranceFee", self.insurance_fee)
        writer.write_bool_value("insuranceOffered", self.insurance_offered)
        writer.write_enum_value("optionType", self.option_type)
        writer.write_object_value("packageHandlingCost", self.package_handling_cost)
        writer.write_str_value("rateTableId", self.rate_table_id)
        writer.write_str_value("shippingDiscountProfileId", self.shipping_discount_profile_id)
        writer.write_bool_value("shippingPromotionOffered", self.shipping_promotion_offered)
        writer.write_collection_of_object_values("shippingServices", self.shipping_services)
        writer.write_additional_data_value(self.additional_data)
    

