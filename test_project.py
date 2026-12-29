import pytest

from project import (
    calculate_isa_properties,
    calculate_lift_and_drag,
    calculate_mach_number,
)


def test_isa_sea_level():
    temperature, pressure, density, sound_speed = calculate_isa_properties(0)

    assert temperature == pytest.approx(288.15)
    assert pressure == pytest.approx(101325.0)
    assert density == pytest.approx(1.225, abs=0.01)
    assert sound_speed == pytest.approx(340.3, abs=0.1)


def test_isa_invalid_altitude():
    with pytest.raises(ValueError):
        calculate_isa_properties(-1)

    with pytest.raises(ValueError):
        calculate_isa_properties(20001)


def test_lift_and_drag():
    lift, drag = calculate_lift_and_drag(70, 0, 30, 0.5, 0.02)

    assert lift > 0
    assert drag > 0
    assert lift > drag


def test_invalid_lift_and_drag():
    with pytest.raises(ValueError):
        calculate_lift_and_drag(0, 0, 30, 0.5, 0.02)

    with pytest.raises(ValueError):
        calculate_lift_and_drag(70, 0, 0, 0.5, 0.02)

    with pytest.raises(ValueError):
        calculate_lift_and_drag(70, 0, 30, -0.5, 0.02)


def test_invalid_mach_number():
    with pytest.raises(ValueError):
        calculate_mach_number(0, 0)

    with pytest.raises(ValueError):
        calculate_mach_number(-100, 0)
