#!/usr/bin/env python3
"""App simples de otimização com gradiente descendente."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from typing import Callable, List, Tuple


Vector = List[float]


def quadratic(point: Vector) -> float:
    x, y = point
    return (x - 3) ** 2 + (y + 1) ** 2


def quadratic_grad(point: Vector) -> Vector:
    x, y = point
    return [2 * (x - 3), 2 * (y + 1)]


def rosenbrock(point: Vector) -> float:
    x, y = point
    return 100 * (y - x**2) ** 2 + (1 - x) ** 2


def rosenbrock_grad(point: Vector) -> Vector:
    x, y = point
    return [
        -400 * x * (y - x**2) - 2 * (1 - x),
        200 * (y - x**2),
    ]


FUNCTIONS: dict[str, Tuple[Callable[[Vector], float], Callable[[Vector], Vector]]] = {
    "quadratic": (quadratic, quadratic_grad),
    "rosenbrock": (rosenbrock, rosenbrock_grad),
}


@dataclass
class OptimizationResult:
    point: Vector
    value: float
    history: List[float]


def gradient_descent(
    func: Callable[[Vector], float],
    grad: Callable[[Vector], Vector],
    start: Vector,
    step: float,
    iterations: int,
) -> OptimizationResult:
    point = start[:]
    history: List[float] = []
    for _ in range(iterations):
        value = func(point)
        history.append(value)
        gradient = grad(point)
        point = [p - step * g for p, g in zip(point, gradient)]
    return OptimizationResult(point=point, value=func(point), history=history)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="App simples de otimização com gradiente descendente.",
    )
    parser.add_argument(
        "--function",
        choices=FUNCTIONS.keys(),
        default="quadratic",
        help="Função a otimizar.",
    )
    parser.add_argument(
        "--start",
        type=float,
        nargs=2,
        metavar=("X", "Y"),
        default=[0.0, 0.0],
        help="Ponto inicial (x y).",
    )
    parser.add_argument(
        "--step",
        type=float,
        default=0.01,
        help="Tamanho do passo.",
    )
    parser.add_argument(
        "--iterations",
        type=int,
        default=1000,
        help="Número de iterações.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    func, grad = FUNCTIONS[args.function]
    result = gradient_descent(func, grad, args.start, args.step, args.iterations)
    print("Resultado da otimização")
    print(f"Função: {args.function}")
    print(f"Ponto final: {result.point}")
    print(f"Valor final: {result.value:.6f}")
    print(f"Valor inicial: {result.history[0]:.6f}")


if __name__ == "__main__":
    main()
