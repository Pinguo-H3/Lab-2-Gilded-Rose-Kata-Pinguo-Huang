import unittest
from gilded_rose import Item, GildedRose

class TestRulesSmoke(unittest.TestCase):
    def run_one_day(self, item):
        gr = GildedRose([item])
        gr.update_quality()
        return item

    def test_aged_brie_increases(self):
        item = Item("Aged Brie", 2, 0)
        self.run_one_day(item)
        self.assertEqual(item.quality, 1)
        self.assertEqual(item.sell_in, 1)

    def test_quality_never_negative(self):
        item = Item("+5 Dexterity Vest", 10, 0)
        self.run_one_day(item)
        self.assertEqual(item.quality, 0)

    def test_backstage_ranges_basic(self):
        item = Item("Backstage passes to a TAFKAL80ETC concert", 11, 10)
        self.run_one_day(item)
        self.assertEqual((item.sell_in, item.quality), (10, 11))
        self.run_one_day(item)   
        self.assertEqual((item.sell_in, item.quality), (9, 13))

    def test_sulfuras_immutable(self):
        item = Item("Sulfuras, Hand of Ragnaros", 0, 80)
        self.run_one_day(item)
        self.assertEqual((item.sell_in, item.quality), (0, 80))

if __name__ == "__main__":
    unittest.main()
