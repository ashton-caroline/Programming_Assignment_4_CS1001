import unittest
from data import CountyDemographics
from hw4 import parse_operation, execute_operation, process_operations


class TestHW4(unittest.TestCase):

    def setUp(self):
        self.county1 = CountyDemographics(
            {},
            "County A",
            {
                "Bachelor's Degree or Higher": 50.0,
                "High School or Higher": 90.0
            },
            {"White Alone": 60.0},
            {"Persons Below Poverty Level": 10.0},
            {"2014 Population": 100},
            "CA"
        )

        self.county2 = CountyDemographics(
            {},
            "County B",
            {
                "Bachelor's Degree or Higher": 40.0,
                "High School or Higher": 75.0
            },
            {"White Alone": 30.0},
            {"Persons Below Poverty Level": 20.0},
            {"2014 Population": 200},
            "CA"
        )

        self.county3 = CountyDemographics(
            {},
            "County C",
            {
                "Bachelor's Degree or Higher": 20.0,
                "High School or Higher": 70.0
            },
            {"White Alone": 50.0},
            {"Persons Below Poverty Level": 30.0},
            {"2014 Population": 300},
            "WA"
        )

        self.counties = [
            self.county1,
            self.county2,
            self.county3
        ]

    def test_parse_display(self):
        self.assertEqual(
            parse_operation("display"),
            ("display", "", 0.0)
        )

    def test_parse_state(self):
        self.assertEqual(
            parse_operation("filter-state:CA"),
            ("filter-state", "CA", 0.0)
        )

    def test_parse_numeric(self):
        result = parse_operation(
            "filter-gt:Education.High School or Higher:80.5"
        )

        self.assertEqual(result[0], "filter-gt")
        self.assertEqual(
            result[1], "Education.High School or Higher"
        )
        self.assertAlmostEqual(result[2], 80.5)

    def test_parse_whitespace(self):
        self.assertEqual(
            parse_operation("  filter-state : CA  "),
            ("filter-state", "CA", 0.0)
        )

    def test_parse_blank(self):
        self.assertEqual(parse_operation("   \n"), None)

    def test_unknown_operation(self):
        with self.assertRaises(ValueError):
            parse_operation("unknown")

    def test_invalid_number(self):
        with self.assertRaises(ValueError):
            parse_operation(
                "filter-gt:Ethnicities.White Alone:abc"
            )

    def test_unsupported_field(self):
        with self.assertRaises(ValueError):
            parse_operation("percent:Invalid.Field")

    def test_missing_state(self):
        with self.assertRaises(ValueError):
            parse_operation("filter-state:")

    def test_incorrect_argument_count(self):
        with self.assertRaises(ValueError):
            parse_operation("display:CA")

    def test_execute_state(self):
        result = execute_operation(
            self.counties,
            ("filter-state", "CA", 0.0)
        )

        self.assertEqual(
            result, [self.county1, self.county2]
        )

    def test_execute_greater_than(self):
        result = execute_operation(
            self.counties,
            (
                "filter-gt",
                "Education.Bachelor's Degree or Higher",
                40.0
            )
        )

        self.assertEqual(result, [self.county1])

    def test_execute_less_than(self):
        result = execute_operation(
            self.counties,
            (
                "filter-lt",
                "Education.Bachelor's Degree or Higher",
                40.0
            )
        )

        self.assertEqual(result, [self.county3])

    def test_chained_filters(self):
        lines = [
            "filter-state:CA",
            "filter-gt:Education.High School or Higher:80"
        ]

        result = process_operations(lines, self.counties)

        self.assertEqual(result, [self.county1])
        self.assertEqual(len(self.counties), 3)

    def test_invalid_then_valid(self):
        lines = [
            "filter-state:CA",
            "",
            "invalid-operation",
            "filter-lt:Education.High School or Higher:80"
        ]

        result = process_operations(lines, self.counties)

        self.assertEqual(result, [self.county2])

    def test_empty_result(self):
        lines = [
            "filter-state:XX",
            "population-total"
        ]

        result = process_operations(lines, self.counties)

        self.assertEqual(result, [])

    def test_empty_percentage(self):
        with self.assertRaises(ValueError):
            execute_operation(
                [],
                ("percent", "Ethnicities.White Alone", 0.0)
            )

    def test_population_keeps_list(self):
        result = execute_operation(
            self.counties,
            ("population-total", "", 0.0)
        )

        self.assertEqual(result, self.counties)


if __name__ == "__main__":
    unittest.main()