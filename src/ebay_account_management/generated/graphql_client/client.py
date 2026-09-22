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

from typing import Any, Optional, Union

from .add_to_watch_list import AddToWatchList
from .async_base_client import AsyncBaseClient
from .base_model import UNSET, UnsetType
from .create_or_replace_user_note import CreateOrReplaceUserNote
from .delete_user_note import DeleteUserNote
from .input_types import (
    AddToWatchListInput,
    CreateOrReplaceUserNoteInput,
    DeleteUserNoteInput,
    ItemBiddingActivityInput,
    PageInfoInput,
    RemoveFromWatchListInput,
    UserBiddingActivityInput,
    UserCustomListsInput,
    UserWatchListInput,
)
from .item_bidding_activity import ItemBiddingActivity
from .remove_all_from_watch_list import RemoveAllFromWatchList
from .remove_from_watch_list import RemoveFromWatchList
from .user import User
from .user_bidding_activity import UserBiddingActivity
from .user_custom_lists import UserCustomLists
from .user_watch_list import UserWatchList


def gql(q: str) -> str:
    return q


class EBayGraphQLGeneratedClient(AsyncBaseClient):
    async def add_to_watch_list(
        self, input: AddToWatchListInput, **kwargs: Any
    ) -> AddToWatchList:
        query = gql("""
            mutation AddToWatchList($input: AddToWatchListInput!) {
              addToWatchList(input: $input) {
                __typename
                ... on AddToWatchListFailure {
                  errorCode
                  errorMessage
                  failedItems {
                    item {
                      itemId
                    }
                    reason
                  }
                  watchListCount
                  watchListMaximum
                }
                ... on AddToWatchListPartialFailure {
                  addedItems {
                    itemId
                  }
                  errorCode
                  failedItems {
                    item {
                      itemId
                    }
                    reason
                  }
                  errorMessage
                  watchListCount
                  watchListMaximum
                }
                ... on AddToWatchListSuccess {
                  addedItems {
                    itemId
                  }
                  watchListCount
                  watchListMaximum
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="AddToWatchList", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return AddToWatchList.model_validate(data)

    async def create_or_replace_user_note(
        self,
        input: Union[Optional[CreateOrReplaceUserNoteInput], UnsetType] = UNSET,
        **kwargs: Any,
    ) -> CreateOrReplaceUserNote:
        query = gql("""
            mutation CreateOrReplaceUserNote($input: CreateOrReplaceUserNoteInput) {
              createOrReplaceUserNote(input: $input) {
                __typename
                ... on CreateOrReplaceUserNoteSuccess {
                  userNote {
                    note
                    orderLineItemId
                  }
                }
                ... on ReferenceArgumentsNotFound {
                  argumentNames
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="CreateOrReplaceUserNote",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return CreateOrReplaceUserNote.model_validate(data)

    async def delete_user_note(
        self,
        input: Union[Optional[DeleteUserNoteInput], UnsetType] = UNSET,
        **kwargs: Any,
    ) -> DeleteUserNote:
        query = gql("""
            mutation DeleteUserNote($input: DeleteUserNoteInput) {
              deleteUserNote(input: $input) {
                __typename
                ... on DeleteUserNoteSuccess {
                  userNote {
                    note
                    orderLineItemId
                  }
                }
                ... on ReferenceArgumentsNotFound {
                  argumentNames
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="DeleteUserNote", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return DeleteUserNote.model_validate(data)

    async def item_bidding_activity(
        self,
        input: ItemBiddingActivityInput,
        active_bid_history_records_pagination_input: Union[
            Optional[PageInfoInput], UnsetType
        ] = UNSET,
        cancelled_bid_history_records_pagination_input: Union[
            Optional[PageInfoInput], UnsetType
        ] = UNSET,
        retracted_bid_history_records_pagination_input: Union[
            Optional[PageInfoInput], UnsetType
        ] = UNSET,
        **kwargs: Any,
    ) -> ItemBiddingActivity:
        query = gql("""
            query ItemBiddingActivity($input: ItemBiddingActivityInput!, $activeBidHistoryRecords_paginationInput: PageInfoInput, $cancelledBidHistoryRecords_paginationInput: PageInfoInput, $retractedBidHistoryRecords_paginationInput: PageInfoInput) {
              itemBiddingActivity(input: $input) {
                itemBiddingActivity {
                  activeBidHistoryRecords(
                    paginationInput: $activeBidHistoryRecords_paginationInput
                  ) {
                    bidHistoryRecords {
                      bidAmount {
                        converted {
                          currency
                          value
                        }
                        original {
                          currency
                          value
                        }
                      }
                    }
                    paginationOutput {
                      nextCursor
                      previousCursor
                    }
                  }
                  cancelledBidHistoryRecords(
                    paginationInput: $cancelledBidHistoryRecords_paginationInput
                  ) {
                    paginationOutput {
                      nextCursor
                      previousCursor
                    }
                    bidHistoryRecords {
                      bidder {
                        userId
                        username
                      }
                      bidAmount {
                        converted {
                          currency
                          value
                        }
                        original {
                          currency
                          value
                        }
                      }
                    }
                  }
                  retractedBidHistoryRecords(
                    paginationInput: $retractedBidHistoryRecords_paginationInput
                  ) {
                    paginationOutput {
                      nextCursor
                      previousCursor
                    }
                    bidHistoryRecords {
                      bidAmount {
                        converted {
                          currency
                          value
                        }
                        original {
                          currency
                          value
                        }
                      }
                    }
                  }
                  leadingBid {
                    buyerBiddingSummary {
                      bidsWithSellerPercentage
                      itemBids {
                        bidCount
                        mostRecentBidAt
                      }
                      totalBidCount
                      retractedBidCount
                      uniqueListingCategoryBidCount
                      uniqueSellerBidCount
                    }
                    bidder {
                      username
                      userId
                      shippingZone {
                        countryCode
                        postalCode
                        stateOrProvince
                      }
                    }
                    bidAmount {
                      converted {
                        currency
                        value
                      }
                      original {
                        currency
                        value
                      }
                    }
                    bidMetadata {
                      __typename
                      placedAt
                    }
                  }
                  reservePriceMet
                  bidStatistics {
                    userSubmittedBidCount
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {
            "input": input,
            "activeBidHistoryRecords_paginationInput": active_bid_history_records_pagination_input,
            "cancelledBidHistoryRecords_paginationInput": cancelled_bid_history_records_pagination_input,
            "retractedBidHistoryRecords_paginationInput": retracted_bid_history_records_pagination_input,
        }
        response = await self.execute(
            query=query,
            operation_name="ItemBiddingActivity",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return ItemBiddingActivity.model_validate(data)

    async def remove_all_from_watch_list(self, **kwargs: Any) -> RemoveAllFromWatchList:
        query = gql("""
            mutation RemoveAllFromWatchList {
              removeAllFromWatchList {
                __typename
                ... on RemoveAllFromWatchListSuccess {
                  numberOfItemsUnwatched
                }
              }
            }
            """)
        variables: dict[str, object] = {}
        response = await self.execute(
            query=query,
            operation_name="RemoveAllFromWatchList",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return RemoveAllFromWatchList.model_validate(data)

    async def remove_from_watch_list(
        self, input: RemoveFromWatchListInput, **kwargs: Any
    ) -> RemoveFromWatchList:
        query = gql("""
            mutation RemoveFromWatchList($input: RemoveFromWatchListInput!) {
              removeFromWatchList(input: $input) {
                __typename
                ... on RemoveFromWatchListFailure {
                  errorCode
                  failedItems {
                    item {
                      itemId
                    }
                    reason
                  }
                  errorMessage
                  watchListCount
                  watchListMaximum
                }
                ... on RemoveFromWatchListPartialFailure {
                  errorCode
                  errorMessage
                  failedItems {
                    item {
                      itemId
                    }
                    reason
                  }
                  numberOfItemsUnwatched
                  removedItems {
                    itemId
                  }
                  watchListCount
                  watchListMaximum
                }
                ... on RemoveFromWatchListSuccess {
                  numberOfItemsUnwatched
                  watchListCount
                  removedItems {
                    itemId
                  }
                  watchListMaximum
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="RemoveFromWatchList",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return RemoveFromWatchList.model_validate(data)

    async def user(self, **kwargs: Any) -> User:
        query = gql("""
            query User {
              user {
                username
                userIdLastChangedAt
                userIdChanged
                userId
                userCreatedAt
                registrationMarketPlace
                newUser
                individualIdentityProfile {
                  email
                  lastName
                  firstName
                  middleName
                  primaryPhone {
                    dialCode
                    countryCode
                    phoneNumber
                    phoneNumberType
                  }
                  profileAddress {
                    __typename
                    addressLine1
                    addressLine2
                    city
                    countryCode
                    postalCode
                    stateOrProvince
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {}
        response = await self.execute(
            query=query, operation_name="User", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return User.model_validate(data)

    async def user_bidding_activity(
        self, input: UserBiddingActivityInput, **kwargs: Any
    ) -> UserBiddingActivity:
        query = gql("""
            query UserBiddingActivity($input: UserBiddingActivityInput!) {
              userBiddingActivity(input: $input) {
                auctions {
                  itemId
                  auctionDataSummary {
                    bidStatistics {
                      userSubmittedBidCount
                    }
                    leadingBid {
                      bidAmount {
                        converted {
                          value
                          currency
                        }
                        original {
                          currency
                          value
                        }
                      }
                      bidder {
                        userId
                        username
                      }
                    }
                    itemId
                    bidderAuctionDetails {
                      userBiddingStatus
                      maxBid {
                        original {
                          value
                          currency
                        }
                      }
                      minimumQualifyingBidForMaxBid {
                        original {
                          currency
                          value
                        }
                      }
                      userPowerBids {
                        original {
                          value
                          currency
                        }
                      }
                    }
                  }
                }
                paginationOutput {
                  nextCursor
                  previousCursor
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="UserBiddingActivity",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return UserBiddingActivity.model_validate(data)

    async def user_custom_lists(
        self,
        input: Union[Optional[UserCustomListsInput], UnsetType] = UNSET,
        **kwargs: Any,
    ) -> UserCustomLists:
        query = gql("""
            query UserCustomLists($input: UserCustomListsInput) {
              userCustomLists(input: $input) {
                __typename
                ... on UserCustomListsFailure {
                  errorCode
                  errorMessage
                  failedCustomLists {
                    customListId
                    reason
                  }
                }
                ... on UserCustomListsPartialFailure {
                  customLists {
                    customListId
                    itemCount
                    items {
                      pagination {
                        nextCursor
                        previousCursor
                      }
                      results {
                        addedAt
                        item {
                          itemId
                        }
                      }
                    }
                    name
                  }
                  errorCode
                  errorMessage
                  failedCustomLists {
                    customListId
                    reason
                  }
                  totalCount
                }
                ... on UserCustomListsSuccess {
                  customLists {
                    customListId
                    itemCount
                    items {
                      pagination {
                        nextCursor
                        previousCursor
                      }
                      results {
                        addedAt
                        item {
                          itemId
                        }
                      }
                    }
                    name
                  }
                  totalCount
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="UserCustomLists", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return UserCustomLists.model_validate(data)

    async def user_watch_list(
        self,
        input: Union[Optional[UserWatchListInput], UnsetType] = UNSET,
        **kwargs: Any,
    ) -> UserWatchList:
        query = gql("""
            query UserWatchList($input: UserWatchListInput) {
              userWatchList(input: $input) {
                items {
                  item {
                    itemId
                    userNotes {
                      note
                      orderLineItemId
                    }
                  }
                  startedWatchingAt
                  startedWatchingPrice {
                    original {
                      currency
                      value
                    }
                  }
                }
                pagination {
                  nextCursor
                  previousCursor
                }
                watchListCount
                watchListMaximum
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="UserWatchList", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return UserWatchList.model_validate(data)
