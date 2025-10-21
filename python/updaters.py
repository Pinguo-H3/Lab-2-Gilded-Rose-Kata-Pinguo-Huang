from typing import Protocol, Dict, Type, TYPE_CHECKING

if TYPE_CHECKING:
    from gilded_rose import Item

MIN_Q = 0
MAX_Q = 50

def clamp(q: int) -> int:
    return max(MIN_Q, min(MAX_Q, q))


class Updater(Protocol):
    def update(self, item: "Item") -> None: ...


class NormalUpdater:
    def update(self, item: "Item") -> None:
        delta = -1 if item.sell_in > 0 else -2
        item.quality = clamp(item.quality + delta)
        item.sell_in -= 1


class AgedBrieUpdater:
    def update(self, item: "Item") -> None:
        delta = 1 if item.sell_in > 0 else 2
        item.quality = clamp(item.quality + delta)
        item.sell_in -= 1


class BackstagePassUpdater:
    def update(self, item: "Item") -> None:
        pre = item.sell_in
        inc = 1
        if pre < 11:
            inc += 1
        if pre < 6:
            inc += 1

        item.quality = clamp(item.quality + inc)

        item.sell_in -= 1

        if item.sell_in < 0:
            item.quality = 0



class SulfurasUpdater:
    def update(self, item: "Item") -> None:
        pass


class ConjuredUpdater:
    def update(self, item: "Item") -> None:

        delta = -2 if item.sell_in > 0 else -4
        item.quality = clamp(item.quality + delta)
        item.sell_in -= 1


_REGISTRY: Dict[str, Type[Updater]] = {
    "Aged Brie": AgedBrieUpdater,
    "Backstage passes to a TAFKAL80ETC concert": BackstagePassUpdater,
    "Sulfuras, Hand of Ragnaros": SulfurasUpdater,
    "Conjured Mana Cake": NormalUpdater,
}


def get_updater(item: "Item") -> Updater:
    cls = _REGISTRY.get(item.name, NormalUpdater)
    return cls()
