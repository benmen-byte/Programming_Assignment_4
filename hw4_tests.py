import unittest
import hw4
from hw3_tests import reduced_data

class TestCases (unittest.TestCase):
    
     # Tests for validate_field
    def test_validate_field_valid(self):
        self.assertEqual(hw4.validate_field("Education.High School or Higher"), None)

    def test_validate_field_invalid(self):
        self.assertRaises(ValueError, hw4.validate_field, "ABC")

     # Tests for parse_operation
    def test_parse_operation_1(self):
        self.assertEqual(hw4.parse_operation("filter-state : CA"), ["filter-state", "CA"])

    def test_parse_operation_2(self):
        self.assertEqual(hw4.parse_operation("filter-gt:Education.High School or Higher:80"), ["filter-gt", "Education.High School or Higher", 80.0])

    def test_parse_operation_3(self):
        self.assertRaises(ValueError, hw4.parse_operation, "IDK")


    # Tests for filter_counties

    def test_filter_counties_1(self):
        self.assertEqual(hw4.filter_counties(reduced_data, "Education.High School or Higher", 82.2, "filter-lt"), [reduced_data[5]])

    def test_filter_counties_2(self):
        self.assertEqual(hw4.filter_counties(reduced_data, "Ethnicities.Hispanic or Latino", 22.0, "filter-gt"), [reduced_data[3]])

    def test_filter_counties_3(self):
               self.assertEqual(hw4.filter_counties(reduced_data, "Education.High School or Higher", 100.0, "filter-gt"), [])

    # Tests for get_population
    def test_get_population_1(self):
        counties = [reduced_data[2]]
        self.assertAlmostEqual(hw4.get_population(counties, "Education.Bachelor's Degree or Higher"), 87911.145)

    def test_get_population_4(self):
        self.assertEqual(hw4.get_population([], "Income.Persons Below Poverty Level"), 0.0)


    # Tests for get_percent
    def test_get_percent_2(self):
        counties = [reduced_data[2]]
        self.assertAlmostEqual(hw4.get_percent(counties, "Ethnicities.Hispanic or Latino"), 22.0)

    def test_get_percent_4(self):
        self.assertRaises(ValueError, hw4.get_percent, [], "Income.Persons Below Poverty Level")



    # Tests for execute_operation
    def test_execute_operation_1(self):
        self.assertEqual(hw4.execute_operation(reduced_data, ["filter-state", "CA"]), [reduced_data[2], reduced_data[3]])

    def test_execute_operation_4(self):
        self.assertEqual(hw4.execute_operation(reduced_data, ["filter-state", "ZZ"]), [])
if __name__ == "__main__":
    unittest.main()