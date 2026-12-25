"""
Problem: Use ChainMap for layered config

An app reads its settings from three layers. Higher layers win:

    cli_args  >  env_vars  >  defaults

Return a collections.ChainMap that looks each setting up through the
layers, highest first.

  - A cli_args value of None means "flag not given", so it must not hide
    the lower layers. Any other value, even False or 0, does override.
  - Don't merge the layers into a new dict: if env_vars changes later,
    the config must see the change. That live view is what ChainMap is for.
  - Don't modify any of the input dicts.

    config = build_config({"port": 8000, "debug": False}, {"port": 9000}, {"debug": True})
    config["port"] -> 9000, config["debug"] -> True

Write your logic in build_config(), then run this file to see the results.
"""
import collections
import unittest


def build_config(defaults, env_vars, cli_args):
    # TODO: write your logic here
    pass


class TestBuildConfig(unittest.TestCase):
    def setUp(self):
        self.defaults = {"host": "localhost", "port": 8000, "debug": False}
        self.env_vars = {"port": 9000}
        self.cli_args = {"debug": True, "host": None}

    def test_higher_layers_win(self):
        config = build_config(self.defaults, self.env_vars, self.cli_args)
        self.assertEqual(config["port"], 9000)
        self.assertIs(config["debug"], True)

    def test_none_cli_value_does_not_override(self):
        config = build_config(self.defaults, self.env_vars, self.cli_args)
        self.assertEqual(config["host"], "localhost")

    def test_false_and_zero_cli_values_still_override(self):
        config = build_config({"debug": True, "retries": 3}, {}, {"debug": False, "retries": 0})
        self.assertIs(config["debug"], False)
        self.assertEqual(config["retries"], 0)

    def test_sees_later_changes_to_a_layer(self):
        config = build_config(self.defaults, self.env_vars, self.cli_args)
        self.env_vars["port"] = 7000
        self.assertEqual(config["port"], 7000)

    def test_returns_chainmap(self):
        config = build_config(self.defaults, self.env_vars, self.cli_args)
        self.assertIsInstance(config, collections.ChainMap)

    def test_does_not_modify_inputs(self):
        build_config(self.defaults, self.env_vars, self.cli_args)
        self.assertEqual(self.defaults, {"host": "localhost", "port": 8000, "debug": False})
        self.assertEqual(self.env_vars, {"port": 9000})
        self.assertEqual(self.cli_args, {"debug": True, "host": None})


if __name__ == "__main__":
    unittest.main(verbosity=2)
