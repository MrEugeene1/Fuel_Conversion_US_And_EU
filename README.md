# Fuel Consumption Conversion (US and EU)

## Overview
This project provides two Python functions for converting car fuel consumption between the two most common standards:

1. EU format: liters per 100 kilometers (L/100km)
2. US format: miles per gallon (mpg)

The implementation is accurate, readable, and based on official conversion constants.

## Why This Conversion Matters
Fuel economy is reported differently around the world:

- In Europe, a lower L/100km value means better efficiency.
- In the United States, a higher mpg value means better efficiency.

Because these systems move in opposite directions, reliable conversion functions are essential.

## Functions

### liters_100km_to_miles_gallon(liters)
Converts liters per 100km into US miles per gallon.

- Input: liters consumed over 100 km
- Output: miles traveled per 1 gallon

### miles_gallon_to_liters_100km(miles)
Converts US miles per gallon into liters per 100km.

- Input: miles traveled per 1 gallon
- Output: liters consumed over 100 km

## Conversion Constants Used
- 1 American mile = 1609.344 meters
- 1 American gallon = 3.785411784 liters

These exact constants are used in the code.

## Formula Summary

EU to US:
mpg = (miles in 100 km) / (gallons in liters value)

US to EU:
L/100km = liters needed to travel 100 km based on mpg

## Expected Output
When run with the required sample values, the script outputs:

60.31143162393162
31.36194444444444
23.52145833333333
3.9007393587617467
7.490910297239916
10.009131205673757

## How to Run
From the project folder, run:

python Fuel_Coversion_US_And_EU.py

## Project File
- Fuel_Coversion_US_And_EU.py: conversion functions and sample output prints

## Input Validation
The functions raise a ValueError when the input is less than or equal to zero. This avoids invalid physical values for fuel consumption and distance economy.

## Learning Notes
This exercise helps build understanding of:

- Unit conversion accuracy
- Function design and naming
- Writing reversible conversion logic
- Interpreting efficiency metrics across regions

## Quick Interpretation Guide
- Lower L/100km = better fuel economy
- Higher mpg = better fuel economy

Both statements describe the same concept from different regional standards.
