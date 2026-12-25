from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
import random


@dataclass
class Organism:
    energy: int
    age: int = 0


def process_organism(organism: Organism) -> list[Organism]:
    """Simulate one organism for a single generation."""
    organism.age += 1
    organism.energy += random.randint(1, 5)
    organism.energy -= 2

    if organism.energy <= 0 or organism.age > 10:
        return []

    if organism.energy >= 8:
        child = Organism(energy=4)
        organism.energy -= 3
        return [organism, child]

    return [organism]


def run_generation(population: list[Organism]) -> list[Organism]:
    """Process organisms in parallel and create the next generation."""
    if not population:
        return []

    with ProcessPoolExecutor() as executor:
        results = executor.map(process_organism, population)

    next_population = []
    for organisms in results:
        next_population.extend(organisms)

    return next_population


def simulate_evolution(
    initial_population: int = 10,
    generations: int = 5,
) -> list[Organism]:
    """Run the population simulation for a given number of generations."""
    if initial_population < 0 or generations < 0:
        raise ValueError("Population and generations cannot be negative.")

    population = [Organism(energy=5) for _ in range(initial_population)]

    for generation in range(1, generations + 1):
        population = run_generation(population)
        print(f"Generation {generation}: {len(population)} organisms")

        if not population:
            break

    return population


if __name__ == "__main__":
    simulate_evolution()
