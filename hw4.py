import sys
import math
import build_data
import hw3
from data import CountyDemographics


SUPPORTED_FIELDS = [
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


# Parse and validate a line from an operations file.
# input: a line of text
# output: operation, argument, and threshold, or None for a blank line
def parse_operation(line: str) -> tuple[str, str, float] | None:
    if line.strip() == "":
        return None

    parts = line.strip().split(":")
    parts = [part.strip() for part in parts]

    operation = parts[0]

    if operation == "display" or operation == "population-total":
        if len(parts) != 1:
            raise ValueError("Incorrect number of arguments")
        return operation, "", 0.0

    elif operation == "filter-state":
        if len(parts) != 2:
            raise ValueError("Incorrect number of arguments")
        if parts[1] == "":
            raise ValueError("Missing state abbreviation")
        return operation, parts[1], 0.0

    elif operation == "filter-gt" or operation == "filter-lt":
        if len(parts) != 3:
            raise ValueError("Incorrect number of arguments")

        if parts[1] not in SUPPORTED_FIELDS:
            raise ValueError("Unsupported field")

        threshold = float(parts[2])

        if not math.isfinite(threshold):
            raise ValueError("Invalid numeric argument")

        return operation, parts[1], threshold

    elif operation == "population" or operation == "percent":
        if len(parts) != 2:
            raise ValueError("Incorrect number of arguments")

        if parts[1] not in SUPPORTED_FIELDS:
            raise ValueError("Unsupported field")

        return operation, parts[1], 0.0

    else:
        raise ValueError("Unknown operation")


# Execute a validated operation using Project 3 functions.
# input: current counties and a parsed operation
# output: the current list of counties after the operation
def execute_operation(
    counties: list[CountyDemographics],
    parsed: tuple[str, str, float]
) -> list[CountyDemographics]:

    operation, argument, threshold = parsed

    if operation == "display":
        for county in counties:
            print(f"{county.county}, {county.state}")
            print(f"Age: {county.age}")
            print(f"Education: {county.education}")
            print(f"Ethnicities: {county.ethnicities}")
            print(f"Income: {county.income}")
            print(f"Population: {county.population}")
            print()

    elif operation == "filter-state":
        counties = hw3.filter_by_state(counties, argument)
        print(f"Filter: state == {argument} ({len(counties)} entries)")

    elif operation == "population-total":
        total = hw3.population_total(counties)
        print(f"2014 population: {total}")

    else:
        category, key = argument.split(".", 1)

        if operation == "filter-gt":

            if category == "Education":
                counties = hw3.education_greater_than(
                    counties, key, threshold
                )

            elif category == "Ethnicities":
                counties = hw3.ethnicity_greater_than(
                    counties, key, threshold
                )

            elif category == "Income":
                counties = hw3.below_poverty_level_greater_than(
                    counties, threshold
                )

            print(f"Filter: {argument} gt {threshold} ({len(counties)} entries)")

        elif operation == "filter-lt":

            if category == "Education":
                counties = hw3.education_less_than(
                    counties, key, threshold
                )

            elif category == "Ethnicities":
                counties = hw3.ethnicity_less_than(
                    counties, key, threshold
                )

            elif category == "Income":
                counties = hw3.below_poverty_level_less_than(
                    counties, threshold
                )

            print(f"Filter: {argument} lt {threshold} ({len(counties)} entries)")

        elif operation == "population":

            if category == "Education":
                total = hw3.population_by_education(counties, key)

            elif category == "Ethnicities":
                total = hw3.population_by_ethnicity(counties, key)

            else:
                total = hw3.population_below_poverty_level(counties)

            print(f"2014 {argument} population: {total}")

        elif operation == "percent":

            if hw3.population_total(counties) == 0:
                raise ValueError("Percentage is undefined because total population is zero")

            if category == "Education":
                percent = hw3.percent_by_education(counties, key)

            elif category == "Ethnicities":
                percent = hw3.percent_by_ethnicity(counties, key)

            else:
                percent = hw3.percent_below_poverty_level(counties)

            print(f"2014 {argument} percentage: {percent}")

    return counties


# Process each operation in order and report invalid lines.
# input: list of operation lines and original county collection
# output: final filtered list of counties
def process_operations(
    lines: list[str],
    counties: list[CountyDemographics]
) -> list[CountyDemographics]:

    current = counties.copy()

    for line_number, line in enumerate(lines, start=1):
        try:
            parsed = parse_operation(line)

            if parsed is not None:
                current = execute_operation(current, parsed)

        except ValueError as error:
            print(f"Error on line {line_number}: {error}")

    return current


# Run the county demographics operations program.
# input: command-line argument containing the operations file path
# output: None; prints results and errors
def main() -> None:

    if len(sys.argv) != 2:
        print("Error: Provide exactly one operations file.")
        return

    path = sys.argv[1]

    try:
        with open(path, "r") as file:
            lines = file.readlines()

    except OSError:
        print(f"Error: Cannot open file {path}")
        return

    counties = build_data.get_data()

    print(f"Initial number of entries: {len(counties)}")

    process_operations(lines, counties)


if __name__ == "__main__":
    main()