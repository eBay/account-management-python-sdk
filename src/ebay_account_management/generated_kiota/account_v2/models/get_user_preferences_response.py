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
    from .combined_payment_preferences_type import CombinedPaymentPreferencesType
    from .dispatch_cutoff_time_preferences_type import DispatchCutoffTimePreferencesType
    from .end_of_auction_email_preferences_type import EndOfAuctionEmailPreferencesType
    from .get_items_awaiting_payment_preferences_type import GetItemsAwaitingPaymentPreferencesType
    from .seller_exclude_ship_to_location_preferences_type import SellerExcludeShipToLocationPreferencesType
    from .seller_profile_preferences_type import SellerProfilePreferencesType
    from .shipping_carrier_rate_preferences_type import ShippingCarrierRatePreferencesType

@dataclass
class GetUserPreferencesResponse(AdditionalDataHolder, Parsable):
    """
    This type defines the responses for the getUserPreferences method.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This container returns the combined payment preferences when the <code>COMBINED_PAYMENT</code> value is included through the <b>fieldgroups</b> query parameter or when <b>fieldgroups</b>=<code>ALL</code>. It indicates if the seller allows multiple line items from the same buyer to be combined.
    combined_payment_preferences: Optional[CombinedPaymentPreferencesType] = None
    # This container is returned when the <code>DISPATCH_CUTOFF_TIME</code> value is included through the <b>fieldgroups</b> query parameter or when <b>fieldgroups</b>=<code>ALL</code>.
    dispatch_cutoff_time_preference: Optional[DispatchCutoffTimePreferencesType] = None
    # This boolean field indicates whether or not the seller’s account is configured to automatically send an email to buyers with the shipment tracking number for an order.
    email_shipment_tracking_number_preference: Optional[bool] = None
    # This container allows sellers to customize the email sent to buyers immediately after an auction listing is won.
    end_of_auction_email_preferences: Optional[EndOfAuctionEmailPreferencesType] = None
    # This boolean field indicates whether or not the seller’s new listings on the eBay marketplace will automatically use the Global Shipping Program for international shipping. This field is returned when the <code>GLOBAL_SHIPPING_PROGRAM</code> value is included through the <b>fieldgroups</b> query parameter or when <b>fieldgroups</b>=<code>ALL</code>. </br> <b>Note</b>: The Global Shipping Program is only available for the eBay UK marketplace, and the seller must be opted into the program.
    global_shipping_program_listing_preference: Optional[bool] = None
    # This container shows the seller’s preferences for automatically handling unpaid line items.
    items_awaiting_payment_preferences: Optional[GetItemsAwaitingPaymentPreferencesType] = None
    # This boolean field indicates whether or not the seller is opted into the Global Shipping Program on the eBay marketplace. </br><b>Note</b>: The Global Shipping Program is only available for the eBay UK marketplace.
    offer_global_shipping_program_preference: Optional[bool] = None
    # This boolean field indicates whether or not the seller is opted into the Out-of-Stock feature. With this feature, a multiple quantity fixed price listing that runs out of stock will be hidden from eBay search but kept alive. Once the sellers add quantity to the listing, the listing will become active and available again.
    out_of_stock_control_preference: Optional[bool] = None
    # This boolean field indicates whether or not the seller specifies an international shipping service to a particular country for a given listing, the specified service will take precedence and be the listing's default international shipping option for buyers in that country, rather than the Global Shipping Program. </br><b>Note</b>: The Global Shipping Program is only available for the eBay UK marketplace.
    override_gsp_service_with_intl_service_preference: Optional[bool] = None
    # This boolean field indicates whether or not the seller is opted into the Click & Collect feature. </br><b>Note</b>: The Click & Collect feature is only available on the eBay UK, Australia, and Germany marketplaces.
    pickup_dropoff_seller_preference: Optional[bool] = None
    # This boolean field indicates whether or not the seller’s account is configured to have eBay send occasional purchase reminder emails for unpaid line items.
    purchase_reminder_email_preferences: Optional[bool] = None
    # This boolean field indicates whether or not the buyer is required to provide a shipping phone number during checkout.
    required_ship_phone_number_preference: Optional[bool] = None
    # This container shows the list of locations that the seller does not ship to. This list of shipping locations can only be updated in My eBay through Shipping Preferences and not with the <code>setUserPreferences</code> method.
    seller_exclude_ship_to_location_preferences: Optional[SellerExcludeShipToLocationPreferencesType] = None
    # This container is returned when the <code>SELLER_PROFILE</code> value is included through the <b>fieldgroups</b> query parameter or when <b>fieldgroups</b>=<code>ALL</code>.
    seller_profile_preferences: Optional[SellerProfilePreferencesType] = None
    # This container indicates the FedEx, UPS, and US Post Office shipping rate types that are available to the seller. This container is returned when the <code>SHIPPING_CARRIER_RATE</code> value is included through the <b>fieldgroups</b> query parameter or when <b>fieldgroups</b>=<code>ALL</code>. </br><b>Note</b>: This container is only applicable to the eBay US marketplace.
    shipping_carrier_rate_preferences: Optional[ShippingCarrierRatePreferencesType] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetUserPreferencesResponse:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetUserPreferencesResponse
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetUserPreferencesResponse()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .combined_payment_preferences_type import CombinedPaymentPreferencesType
        from .dispatch_cutoff_time_preferences_type import DispatchCutoffTimePreferencesType
        from .end_of_auction_email_preferences_type import EndOfAuctionEmailPreferencesType
        from .get_items_awaiting_payment_preferences_type import GetItemsAwaitingPaymentPreferencesType
        from .seller_exclude_ship_to_location_preferences_type import SellerExcludeShipToLocationPreferencesType
        from .seller_profile_preferences_type import SellerProfilePreferencesType
        from .shipping_carrier_rate_preferences_type import ShippingCarrierRatePreferencesType

        from .combined_payment_preferences_type import CombinedPaymentPreferencesType
        from .dispatch_cutoff_time_preferences_type import DispatchCutoffTimePreferencesType
        from .end_of_auction_email_preferences_type import EndOfAuctionEmailPreferencesType
        from .get_items_awaiting_payment_preferences_type import GetItemsAwaitingPaymentPreferencesType
        from .seller_exclude_ship_to_location_preferences_type import SellerExcludeShipToLocationPreferencesType
        from .seller_profile_preferences_type import SellerProfilePreferencesType
        from .shipping_carrier_rate_preferences_type import ShippingCarrierRatePreferencesType

        fields: dict[str, Callable[[Any], None]] = {
            "combinedPaymentPreferences": lambda n : setattr(self, 'combined_payment_preferences', n.get_object_value(CombinedPaymentPreferencesType)),
            "dispatchCutoffTimePreference": lambda n : setattr(self, 'dispatch_cutoff_time_preference', n.get_object_value(DispatchCutoffTimePreferencesType)),
            "emailShipmentTrackingNumberPreference": lambda n : setattr(self, 'email_shipment_tracking_number_preference', n.get_bool_value()),
            "endOfAuctionEmailPreferences": lambda n : setattr(self, 'end_of_auction_email_preferences', n.get_object_value(EndOfAuctionEmailPreferencesType)),
            "globalShippingProgramListingPreference": lambda n : setattr(self, 'global_shipping_program_listing_preference', n.get_bool_value()),
            "itemsAwaitingPaymentPreferences": lambda n : setattr(self, 'items_awaiting_payment_preferences', n.get_object_value(GetItemsAwaitingPaymentPreferencesType)),
            "offerGlobalShippingProgramPreference": lambda n : setattr(self, 'offer_global_shipping_program_preference', n.get_bool_value()),
            "outOfStockControlPreference": lambda n : setattr(self, 'out_of_stock_control_preference', n.get_bool_value()),
            "overrideGspServiceWithIntlServicePreference": lambda n : setattr(self, 'override_gsp_service_with_intl_service_preference', n.get_bool_value()),
            "pickupDropoffSellerPreference": lambda n : setattr(self, 'pickup_dropoff_seller_preference', n.get_bool_value()),
            "purchaseReminderEmailPreferences": lambda n : setattr(self, 'purchase_reminder_email_preferences', n.get_bool_value()),
            "requiredShipPhoneNumberPreference": lambda n : setattr(self, 'required_ship_phone_number_preference', n.get_bool_value()),
            "sellerExcludeShipToLocationPreferences": lambda n : setattr(self, 'seller_exclude_ship_to_location_preferences', n.get_object_value(SellerExcludeShipToLocationPreferencesType)),
            "sellerProfilePreferences": lambda n : setattr(self, 'seller_profile_preferences', n.get_object_value(SellerProfilePreferencesType)),
            "shippingCarrierRatePreferences": lambda n : setattr(self, 'shipping_carrier_rate_preferences', n.get_object_value(ShippingCarrierRatePreferencesType)),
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
        writer.write_object_value("combinedPaymentPreferences", self.combined_payment_preferences)
        writer.write_object_value("dispatchCutoffTimePreference", self.dispatch_cutoff_time_preference)
        writer.write_bool_value("emailShipmentTrackingNumberPreference", self.email_shipment_tracking_number_preference)
        writer.write_object_value("endOfAuctionEmailPreferences", self.end_of_auction_email_preferences)
        writer.write_bool_value("globalShippingProgramListingPreference", self.global_shipping_program_listing_preference)
        writer.write_object_value("itemsAwaitingPaymentPreferences", self.items_awaiting_payment_preferences)
        writer.write_bool_value("offerGlobalShippingProgramPreference", self.offer_global_shipping_program_preference)
        writer.write_bool_value("outOfStockControlPreference", self.out_of_stock_control_preference)
        writer.write_bool_value("overrideGspServiceWithIntlServicePreference", self.override_gsp_service_with_intl_service_preference)
        writer.write_bool_value("pickupDropoffSellerPreference", self.pickup_dropoff_seller_preference)
        writer.write_bool_value("purchaseReminderEmailPreferences", self.purchase_reminder_email_preferences)
        writer.write_bool_value("requiredShipPhoneNumberPreference", self.required_ship_phone_number_preference)
        writer.write_object_value("sellerExcludeShipToLocationPreferences", self.seller_exclude_ship_to_location_preferences)
        writer.write_object_value("sellerProfilePreferences", self.seller_profile_preferences)
        writer.write_object_value("shippingCarrierRatePreferences", self.shipping_carrier_rate_preferences)
        writer.write_additional_data_value(self.additional_data)
    

