import math

T0 = 288.15           # temperature at sea level in K
P0 = 101325.0         # pressure at sea level in Pa
rho0 = 1.225          # density at sea level in kg/m^3
a0 = 340.294          # speed of sound at sea level in m/s
g0 = 9.80665          # gravitational acceleration in m/s^2

# Troposphere lapse rate
L = 0.0065            # K per meter

# Specific gas constant for air
R = 287.05            # J/(kg·K)

# Tropopause: boundary between troposphere and lower stratosphere
H_TROP = 11000.0      # meters

# Temperature at tropopause (top of troposphere)

T_TROP = T0 - L * H_TROP

# Ratio used in pressure formula in troposphere
EXP_TROPO = g0 / (L * R)


def calculate_isa_properties(altitude_meters):

    if altitude_meters < 0:
        raise ValueError("Altitude cannot be negative")

    if altitude_meters > 20000:
        raise ValueError("Altitude out of supported range")

    h = altitude_meters

    if h <= H_TROP:

        T = T0 - L * h

        P = P0 * (T / T0) ** EXP_TROPO

    else:

        # Temperature is constant (isothermal layer)
        T = T_TROP

        # Pressure at tropopause (h = H_TROP), using troposphere formula
        P_trop = P0 * (T_TROP / T0) ** EXP_TROPO

        # In isothermal layer, pressure decays exponentially:
        # P = P_trop * exp( -g0 * (h - H_TROP) / (R * T_TROP) )
        exponent = -g0 * (h - H_TROP) / (R * T_TROP)
        P = P_trop * math.exp(exponent)

    # Ideal gas law: rho = P / (R * T)
    rho = P / (R * T)

    # Speed of sound in air: a = sqrt(gamma * R * T)
    gamma = 1.4
    a = math.sqrt(gamma * R * T)

    # Return all four properties as a tuple
    return (T, P, rho, a)


def calculate_lift_and_drag(velocity, altitude, wing_area, cl, cd):

    # Velocity must be positive (no zero or negative airspeed)
    if velocity <= 0:
        raise ValueError("Velocity must be positive")

    # Wing area must be positive
    if wing_area <= 0:
        raise ValueError("Wing area must be positive")

    # Lift and drag coefficients should be non-negative
    if cl < 0 or cd < 0:
        raise ValueError("Cl and Cd must be non-negative")

    # We only need densitt (rho) from ISA for lift/drag
    T, P, rho, a = calculate_isa_properties(altitude)

    # q = 0.5 * rho * V^2
    q = 0.5 * rho * (velocity ** 2)

    # ----- LIFT AND DRAG -----

    # L = q * S * Cl
    L = q * wing_area * cl

    # D = q * S * Cd
    D = q * wing_area * cd

    return (L, D)


def calculate_mach_number(velocity, altitude):

    if velocity <= 0:
        raise ValueError("Velocity must be positive")

    T, P, rho, a = calculate_isa_properties(altitude)

    # M = V / a
    M = velocity / a

    return M


def main():

    print("ISA Atmosphere & Aircraft Performance Calculator")
    print("")
    print("Choose an option:")
    print("1. ISA properties at an altitude")
    print("2. Lift & Drag at a given speed and altitude")
    print("3. Mach number at a given speed and altitude")
    print("4. Full analysis (ISA + Lift/Drag + Mach)")
    print("")

    choice = input("Enter 1/2/3/4: ")

    # Validate menu choice
    if choice not in ["1", "2", "3", "4"]:
        print("Invalid option. Please enter 1, 2, 3, or 4.")
        return

    altitude = float(input("Enter altitude (meters): "))

    if altitude < 0:
        print("Altitude cannot be negative.")
        return
    if altitude > 20000:
        print("supported range is 0 to 20,000 metres")
        return

    # For options 2, 3, 4 we also need velocity
    if choice in ["2", "3", "4"]:
        velocity = float(input("Enter true airspeed (m/s): "))
        if velocity <= 0:
            print("Velocity must be positive.")
            return
    else:
        # For option 1, velocity is not needed; set to None or just skip
        velocity = None

    # For options 2 and 4 we also need aircraft parameters
    if choice in ["2", "4"]:
        wing_area = float(input("Enter wing area (m^2): "))
        cl = float(input("Enter lift coefficient (Cl): "))
        cd = float(input("Enter drag coefficient (Cd): "))

        if wing_area <= 0 or cl < 0 or cd < 0:
            print("Invalid aircraft parameters.")
            return
    else:
        wing_area = None
        cl = None
        cd = None

    T, P, rho, a = calculate_isa_properties(altitude)
    T, P, rho, a = calculate_isa_properties(altitude)
    temperature_celsius = T - 273.15
    # 288.15 K - 273.15 = 15.00 °C

    if choice == "1":
        print("")
        print(f"ISA Properties at {altitude:.0f} m:")
        print(f"Temperature: {T:.2f} K ({temperature_celsius:.2f} °C)")
        print(f"Pressure: {P:,.2f} Pa")
        print(f"Density: {rho:.4f} kg/m^3")
        print(f"Speed of sound: {a:.2f} m/s")

    elif choice == "2":
        L, D = calculate_lift_and_drag(velocity, altitude, wing_area, cl, cd)

        print("")
        print(f"Lift and Drag at {altitude:.0f} m and {velocity:.2f} m/s:")
        print(f"Lift: {L:,.2f} N")
        print(f"Drag: {D:,.2f} N")

    elif choice == "3":
        M = calculate_mach_number(velocity, altitude)

        print("")
        print("Mach number at", altitude, "m and", velocity, "m/s:")
        print("Mach:", M)

    elif choice == "4":
        L, D = calculate_lift_and_drag(velocity, altitude, wing_area, cl, cd)
        M = calculate_mach_number(velocity, altitude)

        print("")
        print(f"Full Analysis at {altitude:.0f} m and {velocity:.2f} m/s")
        print("-" * 45)

        print("ISA Properties:")
        print(f"  Temperature: {T:.2f} K ({temperature_celsius:.2f} °C)")
        print(f"  Pressure: {P:,.2f} Pa")
        print(f"  Density: {rho:.4f} kg/m^3")
        print(f"  Speed of sound: {a:.2f} m/s")

        print("")
        print("Aerodynamic Performance:")
        print(f"  Lift: {L:,.2f} N")
        print(f"  Drag: {D:,.2f} N")
        print(f"  Mach number: {M:.3f}")
        print("-" * 45)


if __name__ == "__main__":
    main()
