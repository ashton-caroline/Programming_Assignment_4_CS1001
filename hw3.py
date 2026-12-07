from data import CountyDemographics


# Part 1

# Calculate the total 2014 population.
# input: a list of county objects
# output: the total population as an integer
def population_total(counties: list[CountyDemographics]) -> int:
    total = 0
    for county in counties:
        total += county.population["2014 Population"]
    return int(total)



# Part 2

# Find counties in the specified state.
# input: a list of county objects and a state abbreviation
# output: a list of matching county objects
def filter_by_state(counties: list[CountyDemographics],
                    state: str) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if county.state == state:
            result.append(county)
    return result



# Part 3

# Calculate the population for an education category.
# input: a list of county objects and an education key
# output: the estimated population as a float
def population_by_education(counties: list[CountyDemographics],
                            key: str) -> float:
    total = 0.0
    for county in counties:
        if key in county.education:
            total += county.population["2014 Population"] * county.education[key] / 100
    return total


# Calculate the population for an ethnicity category.
# input: a list of county objects and an ethnicity key
# output: the estimated population as a float
def population_by_ethnicity(counties: list[CountyDemographics],
                            key: str) -> float:
    total = 0.0
    for county in counties:
        if key in county.ethnicities:
            total += county.population["2014 Population"] * county.ethnicities[key] / 100
    return total


# Calculate the population below the poverty level.
# input: a list of county objects
# output: the estimated population below poverty as a float
def population_below_poverty_level(counties: list[CountyDemographics]) -> float:
    total = 0.0
    for county in counties:
        total += county.population["2014 Population"] * county.income["Persons Below Poverty Level"] / 100
    return total



# Part 4

# Calculate the overall education percentage.
# input: a list of county objects and an education key
# output: the population-weighted education percentage
def percent_by_education(counties: list[CountyDemographics],
                         key: str) -> float:
    total = population_total(counties)
    if total == 0:
        return 0.0
    return 100 * population_by_education(counties, key) / total


# Calculate the overall ethnicity percentage.
# input: a list of county objects and an ethnicity key
# output: the population-weighted ethnicity percentage
def percent_by_ethnicity(counties: list[CountyDemographics],
                         key: str) -> float:
    total = population_total(counties)
    if total == 0:
        return 0.0
    return 100 * population_by_ethnicity(counties, key) / total


# Calculate the overall percentage below poverty.
# input: a list of county objects
# output: the population-weighted poverty percentage
def percent_below_poverty_level(counties: list[CountyDemographics]) -> float:
    total = population_total(counties)
    if total == 0:
        return 0.0
    return 100 * population_below_poverty_level(counties) / total



# Part 5

# Find counties above an education percentage threshold.
# input: county list, education key, and threshold
# output: a list of matching county objects
def education_greater_than(counties: list[CountyDemographics],
                           key: str,
                           threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if key in county.education:
            if county.education[key] > threshold:
                result.append(county)
    return result


# Find counties below an education percentage threshold.
# input: county list, education key, and threshold
# output: a list of matching county objects
def education_less_than(counties: list[CountyDemographics],
                        key: str,
                        threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if key in county.education:
            if county.education[key] < threshold:
                result.append(county)
    return result


# Find counties above an ethnicity percentage threshold.
# input: county list, ethnicity key, and threshold
# output: a list of matching county objects
def ethnicity_greater_than(counties: list[CountyDemographics],
                           key: str,
                           threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if key in county.ethnicities:
            if county.ethnicities[key] > threshold:
                result.append(county)
    return result


# Find counties below an ethnicity percentage threshold.
# input: county list, ethnicity key, and threshold
# output: a list of matching county objects
def ethnicity_less_than(counties: list[CountyDemographics],
                        key: str,
                        threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if key in county.ethnicities:
            if county.ethnicities[key] < threshold:
                result.append(county)
    return result


# Find counties above a poverty percentage threshold.
# input: county list and threshold
# output: a list of matching county objects
def below_poverty_level_greater_than(counties: list[CountyDemographics],
                                     threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if county.income["Persons Below Poverty Level"] > threshold:
            result.append(county)
    return result


# Find counties below a poverty percentage threshold.
# input: county list and threshold
# output: a list of matching county objects
def below_poverty_level_less_than(counties: list[CountyDemographics],
                                  threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if county.income["Persons Below Poverty Level"] < threshold:
            result.append(county)
    return result