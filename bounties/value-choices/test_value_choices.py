import unittest
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from parser import Option, OptionError, Parser

def make():
    parser = Parser("tool")
    parser.add_option("format", "f", value=True, choices=["json", "text"], default="auto", help="output format")
    parser.add_option("name", value=True)
    parser.add_option("verbose", "v")
    return parser

class ValueChoices(unittest.TestCase):
    def test_a_listed_value_is_accepted(self):
        for argv in (["--format", "json"], ["--format=json"], ["-f", "json"]):
            values, _ = make().parse(argv)
            self.assertEqual(values["format"], "json")

    def test_another_value_is_reported(self):
        with self.assertRaises(OptionError) as caught:
            make().parse(["--format", "xml"])
        self.assertEqual(str(caught.exception), "option --format: invalid choice 'xml' (choose from json, text)")
        with self.assertRaises(OptionError) as caught:
            make().parse(["-f", ""])
        self.assertEqual(str(caught.exception), "option --format: invalid choice '' (choose from json, text)")

    def test_matching_is_case_sensitive(self):
        with self.assertRaises(OptionError):
            make().parse(["--format=JSON"])

    def test_usage_shows_the_choices(self):
        usage = make().usage()
        self.assertIn("  -f, --format {json,text}  output format\n", usage)
        self.assertIn("  --name NAME\n", usage)

    def test_the_default_is_not_checked(self):
        values, _ = make().parse([])
        self.assertEqual(values["format"], "auto")

    def test_choices_are_kept_as_a_tuple(self):
        parser = make()
        self.assertEqual(parser.options[0].choices, ("json", "text"))
        self.assertIsInstance(parser.options[0].choices, tuple)
        self.assertIsNone(parser.options[1].choices)

    def test_not_for_flags_and_not_empty(self):
        with self.assertRaises(OptionError):
            Option("verbose", choices=["a"])
        with self.assertRaises(OptionError):
            Option("format", value=True, choices=[])

    def test_options_without_choices_are_unchanged(self):
        values, _ = make().parse(["--name", "anything", "-v"])
        self.assertEqual(values["name"], "anything")
        self.assertIs(values["verbose"], True)

if __name__ == "__main__":
    unittest.main()