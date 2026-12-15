from advent_of_code.data_loaders import load_file_as_lines


class FuelCalculator:
    def __init__(self, filename: str) -> None:
        self.masses = [int(mass) for mass in load_file_as_lines(filename)]

    def total_fuel(self, *, compounded: bool = False) -> int:
        if compounded:
            return sum(self.get_compounded_fuel(mass) for mass in self.masses)
        return sum(self.get_fuel(mass) for mass in self.masses)

    def get_compounded_fuel(self, mass: int) -> int:
        """Fuel calculation including the mass of the fuel itself."""
        fuel_mass = self.get_fuel(mass)
        total_fuel_mass = 0
        while fuel_mass > 0:
            total_fuel_mass += fuel_mass
            fuel_mass = self.get_fuel(fuel_mass)
        return total_fuel_mass

    def get_fuel(self, mass: int) -> int:
        """Fuel calculation."""
        return (mass // 3) - 2
