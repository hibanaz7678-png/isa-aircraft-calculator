# ISA Atmosphere & Aircraft Performance Calculator

#### Description:

My project is called **ISA Atmosphere & Aircraft Performance Calculator**. It is a terminal-based Python
calculator that calculates atmospheric values and basic aircraft performance. The program can be used by
students, beginners, and aviation or aerospace learners who want to understand how altitude affects the air and
basic aircraft performance.

When the program is run, the user sees four options in a menu: ISA properties, lift and drag, Mach number, and
full analysis. The user enters altitude in metres for every option. Depending on the selected calculation, they
may also enter true airspeed in metres per second, wing area in square metres, lift coefficient (`Cl`), and drag
coefficient (`Cd`). `Cl` represents how effectively a wing produces lift, while `Cd` represents how much aerodynamic
resistance, or drag, the aircraft produces.

The first function is `calculate_isa_properties(altitude_meters)`. It receives an altitude in metres and
returns four atmospheric properties: temperature, pressure, air density, and speed of sound. Temperature is
returned in Kelvin, pressure is returned in Pascals, density is returned in kilograms per cubic metre, and speed
of sound is returned in metres per second. The function raises a `ValueError` if the altitude is
below zero or above 20,000 metres because those values are outside the range supported by this project.

The second function is `calculate_lift_and_drag(velocity, altitude, wing_area, cl, cd)`. It receives true
airspeed, altitude, wing area, lift coefficient, and drag coefficient. It first calls `calculate_isa_properties`
because the density of the air is needed to calculate lift and drag. The function calculates dynamic pressure
using air density and velocity. The program then uses dynamic pressure, wing area, `Cl`, and `Cd` to estimate
lift and drag. The function returns lift and drag forces in Newtons.

The third function is `calculate_mach_number(velocity, altitude)`. It receives true airspeed and altitude.
It calls `calculate_isa_properties` to find the local speed of sound at the selected altitude. Mach number is
the ratio between aircraft speed and the local speed of sound. This function returns a unitless Mach number.

The file `test_project.py` contains pytest tests for the three main calculation functions. The tests check
standard ISA values at sea level, invalid altitudes, lift and drag calculations, invalid lift and drag inputs,
and invalid Mach-number inputs.

This calculator is for learning and should not be used for real aircraft operation, real flight planning, or
safety decisions.
