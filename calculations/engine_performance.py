"""Calculation helpers. Equations follow the worked calculation in the thesis."""

import math

GRAVITY_M_S2 = 9.8

def calculate_torque_according_to_thesis(
    dead_load_kg: float,
    spring_balance_kg: float,
    wheel_diameter_m: float,
    rope_diameter_m: float,
    gravity_m_s2: float = GRAVITY_M_S2,
) -> float:
    """
    Thesis equation: T = (w1 - w2) * [(D + d) / 2] * g

    D and d are defined in the thesis as wheel diameter and rope diameter.
    This function reproduces the equation as printed; verify apparatus geometry
    before using it as a general-purpose dynamometer model.
    """
    if min(dead_load_kg, spring_balance_kg, wheel_diameter_m, rope_diameter_m) < 0:
        raise ValueError("Inputs cannot be negative.")
    if dead_load_kg < spring_balance_kg:
        raise ValueError("Dead load must be greater than or equal to spring-balance load.")
    effective_term_m = (wheel_diameter_m + rope_diameter_m) / 2
    return (dead_load_kg - spring_balance_kg) * effective_term_m * gravity_m_s2

def calculate_power_w(torque_nm: float, speed_rpm: float, pi_value: float = math.pi) -> float:
    """P = T * (2 * pi * N / 60). pi_value lets you reproduce a hand calculation that used 3.14."""
    if torque_nm < 0 or speed_rpm < 0:
        raise ValueError("Torque and speed cannot be negative.")
    if pi_value <= 0:
        raise ValueError("pi_value must be positive.")
    angular_speed_rad_s = (2 * pi_value * speed_rpm) / 60
    return torque_nm * angular_speed_rad_s

def calculate_worked_example(
    dead_load_kg: float = 2.5,
    spring_balance_kg: float = 0.5,
    wheel_diameter_m: float = 0.14,
    rope_diameter_m: float = 0.20,
    speed_rpm: float = 623,
) -> dict:
    torque = calculate_torque_according_to_thesis(
        dead_load_kg, spring_balance_kg, wheel_diameter_m, rope_diameter_m
    )
    power = calculate_power_w(torque, speed_rpm)
    return {"torque_nm": torque, "power_w": power, "speed_rpm": speed_rpm}
