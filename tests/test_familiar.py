"""A dish a home cook knows carries the statement familiar; a dish that waits for its cuisine section leaves it out.

Every test starts from the small kitchen, whose dish has no familiar mark, and
changes one thing.
"""

import unittest

from tests.small_kitchen import SmallKitchen, cover, review, reviewer
from tools import check, numbers, release, review_hash, viewer, reading

DISH = "graph/dish/buttered-onions.json"
RECIPE = "graph/recipe/buttered-onions.json"
DISH_ID = "dish/buttered-onions"


def mark(value=True, tier="drafted"):
    return {"value": value, "tier": tier}


def with_familiar(thing, statement):
    """The dish with familiar written in its place in the model: after belongs_to, before same_as."""
    same_as = thing.pop("same_as")
    thing["familiar"] = statement
    thing["same_as"] = same_as


class FamiliarCase(unittest.TestCase):
    def setUp(self):
        self.kitchen = SmallKitchen()
        self.addCleanup(self.kitchen.close)

    def issues(self):
        return check.check_repository(self.kitchen.root)

    def found(self):
        return {(issue.path, issue.rule) for issue in self.issues()}

    def mark_dish(self, statement):
        self.kitchen.change(DISH, lambda thing: with_familiar(thing, statement))

    def things(self):
        things, issues = check.read_repository(self.kitchen.root)
        self.assertEqual([], issues)
        return things


class TheShapeOfTheMark(FamiliarCase):
    def test_a_dish_without_the_mark_is_sound(self):
        self.assertNotIn("familiar", self.kitchen.files[DISH])
        self.assertEqual([], self.issues())

    def test_a_familiar_dish_is_sound(self):
        self.mark_dish(mark())
        self.assertEqual([], self.issues())

    def test_a_mark_of_false_is_refused(self):
        self.mark_dish(mark(False))
        self.assertEqual({(DISH, "familiar-false")}, self.found())

    def test_a_mark_without_a_tier_is_refused(self):
        self.mark_dish({"value": True})
        self.assertEqual({(DISH, "missing-field")}, self.found())

    def test_a_mark_with_a_tier_outside_the_list_is_refused(self):
        self.mark_dish(mark(tier="likely"))
        self.assertEqual({(DISH, "not-in-tiers")}, self.found())

    def test_a_mark_that_is_no_true_or_false_is_refused(self):
        self.mark_dish(mark("yes"))
        self.assertEqual({(DISH, "wrong-type")}, self.found())

    def test_a_mark_with_another_field_is_refused(self):
        self.mark_dish({"value": True, "why": "Everyone knows it.", "tier": "drafted"})
        self.assertEqual({(DISH, "unknown-field")}, self.found())

    def test_a_mark_of_null_is_refused(self):
        self.mark_dish(None)
        self.assertEqual({(DISH, "wrong-type")}, self.found())

    def test_the_mark_sits_in_the_order_of_the_model(self):
        self.kitchen.change(DISH, lambda thing: thing.update(familiar=mark()))
        self.assertEqual({(DISH, "field-order")}, self.found())

    def test_only_a_dish_carries_the_mark(self):
        self.kitchen.change(RECIPE, lambda thing: thing.update(familiar=mark()))
        self.assertIn((RECIPE, "unknown-field"), self.found())

    def test_a_field_the_model_does_not_let_be_left_out_is_still_required(self):
        self.kitchen.change(DISH, lambda thing: thing.pop("same_as"))
        self.assertEqual({(DISH, "missing-field")}, self.found())


class TheTierOfTheMark(FamiliarCase):
    def setUp(self):
        super().setUp()
        self.kitchen.add(reviewer())

    def record(self, field=None):
        data = dict(self.kitchen.files[DISH])
        with_familiar(data, mark())
        seen = review_hash.seen(data, field=field)
        self.kitchen.add(review("owner-onions-2026-12-17", "owner", "reviewed", [cover(DISH_ID, seen, field=field)]))

    def test_a_reviewed_mark_with_no_record_is_not_earned(self):
        self.mark_dish(mark(tier="reviewed"))
        self.assertIn((DISH, "tier-not-earned"), self.found())

    def test_the_mark_can_be_reviewed_on_its_own(self):
        self.record(field="familiar")
        self.mark_dish(mark(tier="reviewed"))
        self.assertEqual([], self.issues())

    def test_a_review_of_the_whole_dish_backs_the_mark(self):
        self.record()
        self.mark_dish(mark(tier="reviewed"))
        self.assertEqual([], self.issues())


class TheMarkTravels(FamiliarCase):
    def test_the_artifact_carries_the_mark_unchanged(self):
        self.mark_dish(mark())
        artifact = release.artifact_of(self.things())
        self.assertEqual(mark(), artifact["things"][DISH_ID]["familiar"])

    def test_a_dish_without_the_mark_has_none_in_the_artifact(self):
        artifact = release.artifact_of(self.things())
        self.assertNotIn("familiar", artifact["things"][DISH_ID])

    def test_the_artifact_schema_stays_version_three(self):
        self.mark_dish(mark())
        self.assertEqual(3, release.artifact_of(self.things())["artifactSchemaVersion"])

    def test_the_mark_is_counted_as_a_drafted_statement(self):
        before = numbers.count(self.things())["statements"]["drafted"]
        self.mark_dish(mark())
        self.assertEqual(before + 1, numbers.count(self.things())["statements"]["drafted"])

    def test_familiar_dishes_are_counted(self):
        self.assertEqual((0, 1), numbers.count(self.things())["familiar_dishes"])
        self.mark_dish(mark())
        self.assertEqual((1, 1), numbers.count(self.things())["familiar_dishes"])

    def test_the_viewer_reads_a_dish_with_and_without_the_mark(self):
        model, _ = reading.read_schema(self.kitchen.root)
        details = {"commit": "", "branch": "test"}
        without = viewer.payload(self.things(), model, details)["edges"]
        self.mark_dish(mark())
        self.assertEqual(without, viewer.payload(self.things(), model, details)["edges"])


if __name__ == "__main__":
    unittest.main()
