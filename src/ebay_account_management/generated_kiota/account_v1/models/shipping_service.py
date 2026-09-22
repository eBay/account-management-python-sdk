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
    from .region_set import RegionSet

@dataclass
class ShippingService(AdditionalDataHolder, Parsable):
    """
    This type is used by the <b>shippingServices</b> array, an array that provides details about every domestic and international shipping service option that is defined for the policy.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A complex type that describes the value of a monetary amount as represented by a global currency. When passing in an amount in a request payload, both <b>currency</b> and <b>value</b> fields are required, and both fields are also always returned for an amount in a response field.
    additional_shipping_cost: Optional[Amount] = None
    # This field should be included and set to <code>true</code> for a motor vehicle listing if it will be the buyer's responsibility to pick up the purchased motor vehicle after full payment is made. <br><br>This field is only applicable to motor vehicle listings. In the majority of motor vehicle listings, the seller does make the buyer responsible for pickup or shipment of the vehicle. <br><br>This field is returned if set.<br><br><b>Default</b>: false
    buyer_responsible_for_pickup: Optional[bool] = None
    # This field should be included and set to <code>true</code> for a motor vehicle listing if it will be the buyer's responsibility to arrange for shipment of a motor vehicle. <br><br>This field is only applicable to motor vehicle listings. In the majority of motor vehicle listings, the seller does make the buyer responsible for pickup or shipment of the vehicle. <br><br>This field is returned if set.<br><br><b>Default</b>: false
    buyer_responsible_for_shipping: Optional[bool] = None
    # This field is included and set to <code>true</code> if the seller offers a free domestic shipping option to the buyer. <br><br>This field can only be included and set to <code>true</code> for the first domestic shipping service option specified in the <b>shippingServices</b> array (it is ignored if set for subsequent shipping services or for any international shipping service option). <br><br>The first specified shipping service option has a <b>sortOrder</b> value of <code>1</code> or if the <b>sortOrderId</b> field is not used, it is the shipping service option that's specified first in the <b>shippingServices</b> array.<br><br>This container is returned if set.
    free_shipping: Optional[bool] = None
    # This type consists of the <b>regionIncluded</b> and <b>regionExcluded</b> arrays, which indicate the areas to where the seller does and doesn't ship.
    ship_to_locations: Optional[RegionSet] = None
    # This field sets/indicates the shipping carrier, such as <code>USPS</code>, <code>FedEx</code>, or <code>UPS</code>. Although this field uses the <b>string</b> type, the seller must pass in a pre-defined enumeration value here. <br><br>For a full list of shipping carrier enum values for a specified eBay marketplace, the <a href="/devzone/xml/docs/reference/ebay/GeteBayDetails.html">GeteBayDetails</a> call of the <b>Trading API</b> can be used, and the <b>DetailName</b> field's value should be set to <code>ShippingCarrierDetails</code>. The enum values for each shipping carriers can be found in each <b>ShippingCarrierDetails.ShippingCarrier</b> field in the response payload.<br><br> This field is actually optional, as the shipping carrier is also tied into the <b>shippingServiceCode</b> enum value, and that field is required for every specified shipping service option.<br><br>This field is returned if set.
    shipping_carrier_code: Optional[str] = None
    # A complex type that describes the value of a monetary amount as represented by a global currency. When passing in an amount in a request payload, both <b>currency</b> and <b>value</b> fields are required, and both fields are also always returned for an amount in a response field.
    shipping_cost: Optional[Amount] = None
    # This field sets/indicates the domestic or international shipping service option, such as <code>USPSPriority</code>, <code>FedEx2Day</code>, or <code>UPS3rdDay</code>. Although this field uses the <b>string</b> type, the seller must pass in a pre-defined enumeration value here. <br><br>For a full list of shipping service option enum values for a specified eBay marketplace, the <a href="/devzone/xml/docs/reference/ebay/GeteBayDetails.html">GeteBayDetails</a> call of the <b>Trading API</b> can be used, and the <b>DetailName</b> field's value should be set to <code>ShippingServiceDetails</code>. <br><br>The enum values for each shipping service option can be found in each <b>ShippingServiceDetails.ShippingService</b> field in the response payload. The seller must make sure that the shipping service option is still valid, which is indicated by a <code>true</code> value in the corresponding <b>ValidForSellingFlow</b> boolean field. International shipping service options are typically returned at the top of the response payload, and are indicated by an <b>InternationalService</b> boolean field that reads <code>true</code>. <br><br>The <b>InternationalService</b> boolean field is not returned at all for domestic shipping service options. <br><br> This field is required for every specified shipping service option.
    shipping_service_code: Optional[str] = None
    # The integer value set in this field controls the order of the corresponding domestic or international shipping service option in the View Item and Checkout pages. <br><br>If the <b>sortOrder</b> field is not supplied, the order of domestic and international shipping service options is determined by the order in which they are listed in the API call. <br><br><b>Minimum</b>: 1<br><b>Maximum</b>: 4 (for domestic shipping service) or 5 (for international shipping service).
    sort_order: Optional[int] = None
    # A complex type that describes the value of a monetary amount as represented by a global currency. When passing in an amount in a request payload, both <b>currency</b> and <b>value</b> fields are required, and both fields are also always returned for an amount in a response field.
    surcharge: Optional[Amount] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ShippingService:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ShippingService
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ShippingService()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .region_set import RegionSet

        from .amount import Amount
        from .region_set import RegionSet

        fields: dict[str, Callable[[Any], None]] = {
            "additionalShippingCost": lambda n : setattr(self, 'additional_shipping_cost', n.get_object_value(Amount)),
            "buyerResponsibleForPickup": lambda n : setattr(self, 'buyer_responsible_for_pickup', n.get_bool_value()),
            "buyerResponsibleForShipping": lambda n : setattr(self, 'buyer_responsible_for_shipping', n.get_bool_value()),
            "freeShipping": lambda n : setattr(self, 'free_shipping', n.get_bool_value()),
            "shipToLocations": lambda n : setattr(self, 'ship_to_locations', n.get_object_value(RegionSet)),
            "shippingCarrierCode": lambda n : setattr(self, 'shipping_carrier_code', n.get_str_value()),
            "shippingCost": lambda n : setattr(self, 'shipping_cost', n.get_object_value(Amount)),
            "shippingServiceCode": lambda n : setattr(self, 'shipping_service_code', n.get_str_value()),
            "sortOrder": lambda n : setattr(self, 'sort_order', n.get_int_value()),
            "surcharge": lambda n : setattr(self, 'surcharge', n.get_object_value(Amount)),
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
        writer.write_object_value("additionalShippingCost", self.additional_shipping_cost)
        writer.write_bool_value("buyerResponsibleForPickup", self.buyer_responsible_for_pickup)
        writer.write_bool_value("buyerResponsibleForShipping", self.buyer_responsible_for_shipping)
        writer.write_bool_value("freeShipping", self.free_shipping)
        writer.write_object_value("shipToLocations", self.ship_to_locations)
        writer.write_str_value("shippingCarrierCode", self.shipping_carrier_code)
        writer.write_object_value("shippingCost", self.shipping_cost)
        writer.write_str_value("shippingServiceCode", self.shipping_service_code)
        writer.write_int_value("sortOrder", self.sort_order)
        writer.write_object_value("surcharge", self.surcharge)
        writer.write_additional_data_value(self.additional_data)
    

