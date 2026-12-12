import sys
import hw3
import build_data
from data import CountyDemographics

supported_fields = [
    "Education.Bachelor's Degree or Higher",
    "Education.High School or Higher",
    "Ethnicities.American Indian and Alaska Native Alone",
    "Ethnicities.Asian Alone",
    "Ethnicities.Black Alone",
    "Ethnicities.Hispanic or Latino",
    "Ethnicities.Native Hawaiian and Other Pacific Islander Alone",
    "Ethnicities.Two or More Races",
    "Ethnicities.White Alone",
    "Ethnicities.White Alone, not Hispanic or Latino",
    "Income.Persons Below Poverty Level"
]


#Takes a field name as a string and checks ifit is supported
#Raises a ValueError if field is invalid
#Returns None if the field is valid.
def validate_field(field: str) -> None:
    if field not in supported_fields:
        raise ValueError(f"Unsupported field: {field}")



#Takes line from an operations file as a string, separates the compopnentsby colons, and removes surrounding whitespace
#Returns a list of cleaned strings or floats
def parse_operation(line: str) -> list[str | float]:
    parts = line.split(":")
    result = []

    for part in parts:
        result.append(part.strip())
    if result[0] == "filter-gt" or result[0] == "filter-lt":
        if len(result) != 3:
            raise ValueError("Incorrect argument count")
        
        validate_field(result[1])

        result[2] = float(result[2])


    elif result[0] == "filter-state":
        if len(result) != 2:
            raise ValueError("incorrect argument count")

        if result[1] == "":
            raise ValueError("Missing State Abr")

    elif result [0] == "population" or result[0] == "percent":
        if len(result) != 2:
            raise ValueError("incorrect argument count")

        validate_field(result[1])

    elif result[0] ==  "display" or result[0] == "population-total":
        if len(result) != 1:
            raise ValueError("incorrect argument count")

    else:
        raise ValueError(f"Unknown operation: {result[0]}")
    return result


# Takes a list of counties, a field, a threshold, and an operation.
# Uses Project 3 functions to filter the counties.
# Returns a new list of counties matching the filter.
def filter_counties(counties: list[CountyDemographics], field: str, threshold: float, operation: str) -> list[CountyDemographics]:

    category, key = field.split(".", 1)

    if operation == "filter-gt":
        if category == "Education":
            return hw3.education_greater_than(counties, key, threshold)

        elif category == "Ethnicities":
                return hw3.ethnicity_greater_than(counties, key, threshold)

        elif category == "Income":
            return hw3.below_poverty_level_greater_than(counties, threshold)

    elif operation == "filter-lt":
        if category == "Education":
            return hw3.education_less_than(counties, key, threshold)
        
        elif category == "Ethnicities":
            return hw3.ethnicity_less_than(counties, key, threshold)
        
        elif category == "Income":
            return hw3.below_poverty_level_less_than(counties, threshold)

    raise ValueError("Invalid numeric filter")

# Takes a list of counties and a supported field.
# Returns the estimated population for that field as a float.
def get_population(counties: list[CountyDemographics], field: str) -> float:
    category, key = field.split(".", 1)
    if category == "Education":
        return hw3.population_by_education(counties, key)

    elif category == "Ethnicities":
        return hw3.population_by_ethnicity(counties, key)
    
    elif category == "Income":
        return hw3.population_below_poverty_level(counties)

    raise ValueError("Invalid population field")

# Takes a list of counties and a supported field.
# Returns the population-weighted percentage as a float.
# Raises a ValueError if the total population is zero.
def get_percent(counties: list[CountyDemographics], field:str) -> float:

    if hw3.population_total(counties) == 0:
        raise ValueError("Percentage is undefined — pop = 0")

    category, key = field.split(".", 1)

    if category == "Education":
        return hw3.percent_by_education(counties, key)

    elif category == "Ethnicities":
        return hw3.percent_by_ethnicity(counties, key)

    elif category == "Income":
        return hw3.percent_below_poverty_level(counties)

    raise ValueError("Invalid percentage field")


# Takes a list of counties and a validated operation.
# Executes the operation and prints the result.
# Returns the current list of counties.
def execute_operation(counties: list[CountyDemographics], operation: list[str | float]) -> list[CountyDemographics]:

    name = operation[0]

    if name == "display":
        for county in counties:
            print(county)

    elif name == "filter-state":
        state = operation[1]
        counties = hw3.filter_by_state(counties, state)

        print(f"Filter: state == {state} ({len(counties)} entries)")

    elif name == "filter-gt" or name == "filter-lt":
        field = operation[1]
        threshold = operation[2]

        counties = filter_counties(counties, field, threshold, name)

        if name == "filter-gt":
            print(f"Filter: {field} gt {threshold} ({len(counties)} entries)")

        else:
            print(f"Filter: {field} lt {threshold} ({len(counties)} entries)")
    elif name == "population-total":
        total = hw3.population_total(counties)
        print(f"2014 population: {total}")

    elif name == "population":
        field = operation[1]
        population = get_population(counties, field)

        print(f"2014 {field} population: {population}")

    elif name == "percent":
        field = operation[1]
        percentage = get_percent(counties, field)

        print(f"2014 {field} percentage: {percentage}")

    else: raise ValueError(f"Unknown operation: {name}")

    return counties

# Takes an operations filename and a list of counties.
# Reads and executes each operation in order.
# Prints errors for invalid operations and continues.
# Returns the final list of counties.
def process_operations(filename: str, counties: list[CountyDemographics]) -> list[CountyDemographics]:

    with open(filename, "r") as file:
        line_number = 0
        for line in file:
            line_number += 1

            if line.strip() == "":
                continue

            try:
                operation = parse_operation(line)
                counties = execute_operation(counties, operation)

            except ValueError as error:
                print(f"Error on line {line_number}: {error}")

    return counties


# Runs the program using the operations filename
# provided as a command-line argument.
# Returns None.
def main() -> None:

    if len(sys.argv) != 2:
        print("Error: Expected exactly one operations filename.")
        return

    filename = sys.argv[1]

    counties = build_data.get_data()

    print(f"Initial number of entries: {len(counties)}")

    try:
        process_operations(filename, counties)

    except OSError as error:
        print(f"Error opening or reading file: {error}") 

if __name__ == "__main__":
    main()