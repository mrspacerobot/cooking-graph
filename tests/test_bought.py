"""A preparation a shop sells ready-made carries the statement bought; one a cook only makes leaves it out.

Every test starts from the small kitchen, whose roux has no bought mark, and
changes one thing. A roux whose file has a wrong shape is left out of the graph,
so the recipe that uses it reports issues too: those tests ask only for the
roux's own issue.
"""

import copy
import unittest

from tests.small_kitchen import SmallKitchen, cover, review, reviewer
from tools import check, numbers, release, review_hash, viewer, reading

PREPARATION = "graph/preparation/roux.json"
DISH = "graph/dish/buttered-onions.json"
PREPARATION_ID = "preparation/roux"


def mark(value=True, tier="drafted"):
    return {"value": value, "tier": tier}


def with_bought(thing, statement):
    """The preparation with bought written in its place in the model: after belongs_to, before same_as."""
    same_as = thing.pop("same_as")
    thing["bought"] = statement
    thing["same_as"] = same_as


class BoughtCase(unittest.TestCase):
    def setUp(self):
        self.kitchen = SmallKitchen()
        self.addCleanup(self.kitchen.close)

    def issues(self):
        return check.check_repository(self.kitchen.root)

    def found(self):
        return {(issue.path, issue.rule) for issue in self.issues()}

    def mark_preparation(self, statement):
        self.kitchen.change(PREPARATION, lambda thing: with_bought(thing, statement))

    def things(self):
        things, issues = check.read_repository(self.kitchen.root)
        self.assertEqual([], issues)
        return things


class TheShapeOfTheMark(BoughtCase):
    def test_a_preparation_without_the_mark_is_sound(self):
        self.assertNotIn("bought", self.kitchen.files[PREPARATION])
        self.assertEqual([], self.issues())

    def test_a_bought_preparation_is_sound(self):
        self.mark_preparation(mark())
        self.assertEqual([], self.issues())

    def test_a_mark_of_false_is_refused(self):
        self.mark_preparation(mark(False))
        self.assertEqual({(PREPARATION, "bought-false")}, self.found())

    def test_a_mark_without_a_tier_is_refused(self):
        self.mark_preparation({"value": True})
        self.assertIn((PREPARATION, "missing-field"), self.found())

    def test_a_mark_with_another_field_is_refused(self):
        self.mark_preparation({"value": True, "where": "Every supermarket.", "tier": "drafted"})
        self.assertIn((PREPARATION, "unknown-field"), self.found())

    def test_the_mark_sits_in_the_order_of_the_model(self):
        self.kitchen.change(PREPARATION, lambda thing: thing.update(bought=mark()))
        self.assertIn((PREPARATION, "field-order"), self.found())

    def test_a_dish_does_not_carry_the_mark(self):
        self.kitchen.change(DISH, lambda thing: with_bought(thing, mark()))
        self.assertIn((DISH, "unknown-field"), self.found())


class TheSlugOfTheMark(BoughtCase):
    def an_ingredient_named_roux(self):
        roux = copy.deepcopy(self.kitchen.files["graph/ingredient/flour.json"])
        roux.update(id="ingredient/roux", names={"en": "Shop roux"}, aliases={})
        self.kitchen.add(roux)

    def test_a_bought_preparation_may_not_share_its_slug_with_an_ingredient(self):
        self.mark_preparation(mark())
        self.an_ingredient_named_roux()
        self.assertIn((PREPARATION, "bought-shares-a-slug"), self.found())

    def test_a_preparation_the_cook_only_makes_may_share_its_slug(self):
        self.an_ingredient_named_roux()
        self.assertNotIn((PREPARATION, "bought-shares-a-slug"), self.found())


class TheTierOfTheMark(BoughtCase):
    def setUp(self):
        super().setUp()
        self.kitchen.add(reviewer())

    def test_a_reviewed_mark_with_no_record_is_not_earned(self):
        self.mark_preparation(mark(tier="reviewed"))
        self.assertIn((PREPARATION, "tier-not-earned"), self.found())

    def test_the_mark_can_be_reviewed_on_its_own(self):
        data = dict(self.kitchen.files[PREPARATION])
        with_bought(data, mark())
        seen = review_hash.seen(data, field="bought")
        self.kitchen.add(review("owner-roux-2026-12-18", "owner", "reviewed",
                                [cover(PREPARATION_ID, seen, field="bought")]))
        self.mark_preparation(mark(tier="reviewed"))
        self.assertEqual([], self.issues())


class TheMarkTravels(BoughtCase):
    def test_the_artifact_carries_the_mark_unchanged(self):
        self.mark_preparation(mark())
        artifact = release.artifact_of(self.things())
        self.assertEqual(mark(), artifact["things"][PREPARATION_ID]["bought"])

    def test_a_preparation_without_the_mark_has_none_in_the_artifact(self):
        artifact = release.artifact_of(self.things())
        self.assertNotIn("bought", artifact["things"][PREPARATION_ID])

    def test_bought_preparations_are_counted(self):
        self.assertEqual((0, 2), numbers.count(self.things())["bought_preparations"])
        self.mark_preparation(mark())
        self.assertEqual((1, 2), numbers.count(self.things())["bought_preparations"])

    def test_the_viewer_reads_a_preparation_with_the_mark(self):
        model, _ = reading.read_schema(self.kitchen.root)
        details = {"commit": "", "branch": "test"}
        without = viewer.payload(self.things(), model, details)["edges"]
        self.mark_preparation(mark())
        self.assertEqual(without, viewer.payload(self.things(), model, details)["edges"])


if __name__ == "__main__":
    unittest.main()
