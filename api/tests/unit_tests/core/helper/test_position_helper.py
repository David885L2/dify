from collections import OrderedDict

from core.helper.position_helper import (
    is_filtered,
    pin_position_map,
    sort_by_position_map,
    sort_to_dict_by_position_map,
)


class TestPinPositionMap:
    def test_empty_pin_list(self):
        original = {"a": 0, "b": 1, "c": 2}
        result = pin_position_map(original, pin_list=[])
        assert result == {"a": 0, "b": 1, "c": 2}

    def test_pin_moves_items_to_front(self):
        original = {"a": 0, "b": 1, "c": 2}
        result = pin_position_map(original, pin_list=["c"])
        assert result["c"] == 0
        assert result["a"] == 1
        assert result["b"] == 2

    def test_pin_multiple_items(self):
        original = {"a": 0, "b": 1, "c": 2, "d": 3}
        result = pin_position_map(original, pin_list=["d", "b"])
        assert result["d"] == 0
        assert result["b"] == 1
        assert result["a"] == 2
        assert result["c"] == 3

    def test_pin_item_not_in_original(self):
        original = {"a": 0, "b": 1}
        result = pin_position_map(original, pin_list=["z"])
        assert result["z"] == 0
        assert result["a"] == 1
        assert result["b"] == 2

    def test_empty_original(self):
        result = pin_position_map({}, pin_list=["x"])
        assert result == {"x": 0}


class TestIsFiltered:
    def test_empty_sets(self):
        assert is_filtered(set(), set(), "item", lambda x: x) is False

    def test_no_data(self):
        assert is_filtered({"a"}, set(), None, lambda x: x) is False
        assert is_filtered({"a"}, set(), "", lambda x: x) is False

    def test_exclude_takes_priority(self):
        assert is_filtered({"a"}, {"a"}, "a", lambda x: x) is True

    def test_include_allows_item(self):
        assert is_filtered({"a", "b"}, set(), "a", lambda x: x) is False

    def test_include_filters_out_missing(self):
        assert is_filtered({"a", "b"}, set(), "c", lambda x: x) is True

    def test_exclude_only(self):
        assert is_filtered(set(), {"bad"}, "bad", lambda x: x) is True
        assert is_filtered(set(), {"bad"}, "good", lambda x: x) is False


class TestSortByPositionMap:
    def test_basic_sort(self):
        position_map = {"b": 0, "a": 1, "c": 2}
        data = ["a", "c", "b"]
        result = sort_by_position_map(position_map, data, lambda x: x)
        assert result == ["b", "a", "c"]

    def test_unknown_items_go_to_end(self):
        position_map = {"b": 0, "a": 1}
        data = ["a", "z", "b"]
        result = sort_by_position_map(position_map, data, lambda x: x)
        assert result == ["b", "a", "z"]

    def test_empty_position_map(self):
        data = ["a", "b"]
        result = sort_by_position_map({}, data, lambda x: x)
        assert result == ["a", "b"]

    def test_empty_data(self):
        result = sort_by_position_map({"a": 0}, [], lambda x: x)
        assert result == []


class TestSortToDictByPositionMap:
    def test_returns_ordered_dict(self):
        position_map = {"b": 0, "a": 1}
        data = ["a", "b"]
        result = sort_to_dict_by_position_map(position_map, data, lambda x: x)
        assert isinstance(result, OrderedDict)
        assert list(result.keys()) == ["b", "a"]

    def test_empty_inputs(self):
        result = sort_to_dict_by_position_map({}, [], lambda x: x)
        assert result == OrderedDict()
