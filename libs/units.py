from typing import Callable

type Number = int | float

BASE_UNITS = {
    "length": "m", # meter
    "mass": "kg", # kilogram
    "time": "s", # second
    "temperature": "K", # kelvin
    "current": "A", # ampere
    "amount": "mol", # mole
    "luminosity": "cd" # candela
}

class UnitDimensions(object):
    def __init__(
            self, *,
            length:      Number | None = None,
            mass:        Number | None = None,
            time:        Number | None = None,
            temperature: Number | None = None,
            current:     Number | None = None,
            amount:      Number | None = None,
            luminosity:  Number | None = None
        ):
        default: int = 0
        self.length:      Number = default if length      is None else length
        self.mass:        Number = default if mass        is None else mass
        self.time:        Number = default if time        is None else time
        self.temperature: Number = default if temperature is None else temperature
        self.current:     Number = default if current     is None else current
        self.amount:      Number = default if amount      is None else amount
        self.luminosity:  Number = default if luminosity  is None else luminosity

    # Output

    def __repr__(self) -> str:
        return f"UnitDimensions(length={self.length!r}, " \
            f"mass={self.mass!r}, time={self.time!r}, " \
            f"temperature={self.temperature!r}, current={self.current!r}, " \
            f"amount={self.amount!r}, luminosity={self.luminosity!r})"

    def __str__(self) -> str:
        units: dict[str, Number] = {k: getattr(self, k) for k in BASE_UNITS.keys()}
        get_units: Callable[[Callable[[Number], bool]], list[str]] = \
            lambda f: [
                f"{k}^{abs(v)}" if abs(v) > 1 else k
                for k, v in units.items() if f(v)
            ]
        pos: str = " ".join(get_units(lambda x: x > 0)).strip()
        neg: str = " ".join(get_units(lambda x: x < 0)).strip()

        n: bool = len(neg) > 0
        return f"{"1" * (not pos)}{pos} / {"(" * n}{neg}{")" * n}"

class Unit(object):
    def __init__(self, value: Number, dims: UnitDimensions | None = None):
        self.value: Number = value
        self.dims: UnitDimensions = UnitDimensions() if dims is None else dims

    # Output

    def __repr__(self) -> str:
        return f"Unit(value={self.value!r}, dims={self.dims!r})"

    def __str__(self) -> str:
        return f"{self.value} {self.dims!s}"