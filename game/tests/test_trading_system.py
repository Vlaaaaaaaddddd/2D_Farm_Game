from game.config.recipes import ShopItem
from game.core.enums import ResourceType
from game.core.errors import Errors
from game.entities.systems.resource_storage import ResourceStorage
from game.entities.systems.trading import TradingSystem


def test_buy_resource_item_updates_balance_and_inventory():
    storage = ResourceStorage(wood=0, seeds=0, coins=10)
    trading = TradingSystem(storage)
    item = ShopItem(
        name="Seeds pack",
        item_type="buy",
        resource=ResourceType.SEEDS,
        amount=3,
        cost=4,
    )

    success, _ = trading.buy_item(item)

    assert success is True
    assert storage.coins == 6
    assert storage.seeds == 3


def test_buy_tool_fails_when_already_owned():
    storage = ResourceStorage(coins=10)
    storage.set_tool(ResourceType.HOE.value, True)
    trading = TradingSystem(storage)
    item = ShopItem(
        name="Hoe",
        item_type="buy",
        resource=ResourceType.HOE,
        amount=1,
        cost=5,
    )

    success, error = trading.buy_item(item)

    assert success is False
    assert error == Errors.ALREADY_HAS_HOE
    assert storage.coins == 10


def test_sell_resource_increases_coins_and_removes_inventory():
    storage = ResourceStorage(wood=5, seeds=0, coins=1)
    trading = TradingSystem(storage)
    item = ShopItem(
        name="Sell wood",
        item_type="sell",
        resource=ResourceType.WOOD,
        amount=3,
        price=9,
    )

    success, _ = trading.sell_resource(item)

    assert success is True
    assert storage.wood == 2
    assert storage.coins == 10


def test_sell_resource_fails_with_not_enough_items():
    storage = ResourceStorage(wood=1, seeds=0, coins=1)
    trading = TradingSystem(storage)
    item = ShopItem(
        name="Sell wood",
        item_type="sell",
        resource=ResourceType.WOOD,
        amount=3,
        price=9,
    )

    success, error = trading.sell_resource(item)

    assert success is False
    assert error == Errors.NOT_ENOUGH_WOOD
    assert storage.wood == 1
    assert storage.coins == 1


def test_can_buy_respects_unique_tool_and_balance():
    storage = ResourceStorage(coins=3)
    trading = TradingSystem(storage)
    expensive_item = ShopItem(
        name="Expensive seeds",
        item_type="buy",
        resource=ResourceType.SEEDS,
        amount=1,
        cost=5,
    )
    hoe_item = ShopItem(
        name="Hoe",
        item_type="buy",
        resource=ResourceType.HOE,
        amount=1,
        cost=1,
    )

    assert trading.can_buy(expensive_item) is False
    assert trading.can_buy(hoe_item) is True

    storage.set_tool(ResourceType.HOE.value, True)
    assert trading.can_buy(hoe_item) is False
