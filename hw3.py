from data import CountyDemographics


#Takes a list of counties and returns their total 2014 population.
def population_total(counties: list[CountyDemographics]) -> int:
    total = 0
    for county in counties: #Add the county's 2014 population to total
        total += county.population['2014 Population']

    return total


#Takes a list of counties and a state abbreviation and returns the counties belonging to that state

def filter_by_state(counties: list[CountyDemographics], state: str) -> list[CountyDemographics]:

    result = []

    for county in counties:
        if county.state == state:#check if state matches
            result.append(county)   #append the county if it matches

    return result


#Returns the estimated population for a given education category.
#Takes a list of counties and an education key and returns a float.
def population_by_education(counties: list[CountyDemographics], key: str) -> float:
    total = 0.0
    for county in counties:
        if key in county.education:
            population = county.population["2014 Population"]
            percentage = county.education[key]
            sub_population = population * percentage / 100
            total += sub_population
    return total


#Takes a list of counties and an ethnicity key returns the total estimated population for that ethnicity as a float.
def population_by_ethnicity(counties: list[CountyDemographics], key: str) -> float:
    total = 0.0
    for county in counties:
        if key in county.ethnicities:
            population = county.population["2014 Population"]
            percentage = county.ethnicities[key]
            sub_population = population * percentage /100
            total += sub_population

    return total


#Takes a list of counties and returns the total estimated population of those counties that are below poverty level as a float
def population_below_poverty_level(counties: list[CountyDemographics]) -> float:
    total = 0.0
    for county in counties:
        population = county.population["2014 Population"]
        percent = county.income["Persons Below Poverty Level"]
        sub_pop = population * percent / 100
        total += sub_pop

    return total

#Takes a list of counties and an education key and returns the estimated percent as a float
def percent_by_education(counties: list[CountyDemographics], key: str) -> float:
    sub_population = population_by_education(counties, key)
    total = population_total(counties)

    if total == 0:
        return 0.0

    return (sub_population/total) * 100


# Takes a list of counties and an ethnicity key and returns
# the overall percentage for that ethnicity as a float.
def percent_by_ethnicity(counties: list[CountyDemographics], key: str) -> float:
    sub_population = population_by_ethnicity(counties, key)
    total = population_total(counties)

    if total == 0:
        return 0.0

    return (sub_population/total) * 100


# Takes a list of counties and returns the overall percentage
# of people below the poverty level as a float.
def percent_below_poverty_level(counties: list[CountyDemographics]) -> float:
    sub_population = population_below_poverty_level(counties)
    total = population_total(counties)

    if total == 0:
        return 0.0

    return (sub_population/total) * 100


# Takes a list of counties, an education key, and a threshold
# and returns a list of counties above that education threshold.
def education_greater_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if key in county.education:
            percent = county.education[key]
            if percent > threshold:
                result.append(county)

    return result


# Takes a list of counties, an education key, and a threshold
# and returns a list of counties below that education threshold.
def education_less_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if key in county.education:
            percent = county.education[key]
            if percent < threshold:
                result.append(county)
    
    return result


# Takes a list of counties, an ethnicity key, and a threshold
# and returns a list of counties above that ethnicity threshold.
def ethnicity_greater_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if key in county.ethnicities:
            percent = county.ethnicities[key]
            if percent > threshold:
                result.append(county)

    return result



# Takes a list of counties, an ethnicity key, and a threshold
# and returns a list of counties below that ethnicity threshold.
def ethnicity_less_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        if key in county.ethnicities:
            percent = county.ethnicities[key]
            if percent < threshold:
                result.append(county)

    return result



# Takes a list of counties and a threshold and returns
# a list of counties with a poverty percentage above that threshold.
def below_poverty_level_greater_than(counties: list[CountyDemographics], threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        percent = county.income["Persons Below Poverty Level"]
        if percent > threshold:
            result.append(county)
    
    return result



# Takes a list of counties and a threshold and returns
# a list of counties with a poverty percentage below that threshold.
def below_poverty_level_less_than(counties: list[CountyDemographics], threshold: float) -> list[CountyDemographics]:
    result = []
    for county in counties:
        percent = county.income["Persons Below Poverty Level"]
        if percent < threshold:
            result.append(county)
        
    return result