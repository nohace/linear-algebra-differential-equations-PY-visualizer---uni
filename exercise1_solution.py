"""
Exercise 1: Analysis of the differential equation dy/dt = y(y-2)(y+1)

This script provides solutions for all parts of Exercise 1:
(a) Direction field and solution curves
(b) Limit analysis for different initial conditions
(c) Analysis of solution curve intersections
(d) Analysis of solution behavior for y(0) = 0.5
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
import matplotlib.patches as patches

def dy_dt(t, y):
    """
    The differential equation: dy/dt = y(y-2)(y+1)
    """
    return y * (y - 2) * (y + 1)

def plot_direction_field_and_solutions():
    """
    Part (a): Plot direction field and solution curves
    """
    # Create a grid for the direction field
    t = np.linspace(0, 5, 20)
    y = np.linspace(-2, 4, 20)
    T, Y = np.meshgrid(t, y)
    
    # Calculate the direction field
    dY_dt = Y * (Y - 2) * (Y + 1)
    dT_dt = np.ones_like(dY_dt)
    
    # Normalize for better visualization
    magnitude = np.sqrt(dT_dt**2 + dY_dt**2)
    dT_dt = dT_dt / magnitude
    dY_dt = dY_dt / magnitude
    
    # Create the plot
    plt.figure(figsize=(12, 8))
    
    # Plot direction field
    plt.quiver(T, Y, dT_dt, dY_dt, alpha=0.6, color='lightblue', scale=20)
    
    # Plot equilibrium points
    equilibrium_points = [-1, 0, 2]
    for eq_point in equilibrium_points:
        plt.axhline(y=eq_point, color='red', linestyle='--', alpha=0.7, 
                   label=f'Equilibrium: y = {eq_point}' if eq_point == -1 else "")
    
    # Plot several solution curves
    initial_conditions = [-1.5, -0.5, 0.5, 1.5, 2.5, 3.5]
    colors = ['purple', 'green', 'orange', 'brown', 'pink', 'gray']
    
    for i, y0 in enumerate(initial_conditions):
        # Solve the ODE
        sol = solve_ivp(dy_dt, [0, 5], [y0], t_eval=np.linspace(0, 5, 100))
        plt.plot(sol.t, sol.y[0], color=colors[i], linewidth=2, 
                label=f'y(0) = {y0}')
    
    plt.xlabel('t')
    plt.ylabel('y')
    plt.title('Direction Field and Solution Curves for dy/dt = y(y-2)(y+1)')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.xlim(0, 5)
    plt.ylim(-2, 4)
    plt.show()

def analyze_limits():
    """
    Part (b): Analyze limits for different initial conditions
    """
    print("Part (b): Limit Analysis")
    print("=" * 40)
    
    # For y(0) = 1.9
    print("For y(0) = 1.9:")
    sol_19 = solve_ivp(dy_dt, [0, 10], [1.9], t_eval=np.linspace(0, 10, 1000))
    limit_19 = sol_19.y[0][-1]
    print(f"  Limit as t → ∞: {limit_19:.6f}")
    print(f"  This approaches the equilibrium point y = 0")
    
    # For y(0) = 2.1
    print("\nFor y(0) = 2.1:")
    sol_21 = solve_ivp(dy_dt, [0, 10], [2.1], t_eval=np.linspace(0, 10, 1000))
    limit_21 = sol_21.y[0][-1]
    print(f"  Limit as t → ∞: {limit_21:.6f}")
    print(f"  This approaches the equilibrium point y = 0")
    
    # Plot these specific solutions
    plt.figure(figsize=(10, 6))
    plt.plot(sol_19.t, sol_19.y[0], 'b-', linewidth=2, label='y(0) = 1.9')
    plt.plot(sol_21.t, sol_21.y[0], 'r-', linewidth=2, label='y(0) = 2.1')
    plt.axhline(y=0, color='green', linestyle='--', alpha=0.7, label='Equilibrium y = 0')
    plt.xlabel('t')
    plt.ylabel('y')
    plt.title('Solutions for y(0) = 1.9 and y(0) = 2.1')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()

def analyze_curve_intersections():
    """
    Part (c): Analyze whether solution curves cross each other
    """
    print("\nPart (c): Solution Curve Intersections")
    print("=" * 40)
    print("Do any solution curves ever cross each other?")
    print("Answer: NO")
    print("\nWhy?")
    print("- The differential equation dy/dt = y(y-2)(y+1) is autonomous")
    print("- For autonomous equations, the right-hand side depends only on y, not on t")
    print("- This means that at any given y-value, the slope is the same regardless of t")
    print("- If two solution curves were to cross at a point (t*, y*), they would have")
    print("  the same slope at that point, which would violate the uniqueness theorem")
    print("- The uniqueness theorem guarantees that through any point (t, y) where")
    print("  the function is continuous and Lipschitz, there passes exactly one solution")
    print("- Therefore, solution curves cannot cross each other")

def analyze_y0_half():
    """
    Part (d): Analyze behavior for y(0) = 0.5
    """
    print("\nPart (d): Analysis for y(0) = 0.5")
    print("=" * 40)
    print("If y(0) = 0.5, can y eventually be -1?")
    print("Answer: NO")
    print("\nWhy?")
    print("- The equilibrium points are y = -1, y = 0, and y = 2")
    print("- For y(0) = 0.5, the solution starts between y = 0 and y = 2")
    print("- Since dy/dt = y(y-2)(y+1), when y ∈ (0, 2):")
    print("  - y > 0 (positive)")
    print("  - (y-2) < 0 (negative)")
    print("  - (y+1) > 0 (positive)")
    print("  - Therefore, dy/dt < 0 (negative)")
    print("- This means the solution decreases from y = 0.5")
    print("- The solution will approach the equilibrium point y = 0")
    print("- It cannot cross y = 0 to reach y = -1 because y = 0 is an equilibrium")
    print("- The solution is bounded between y = 0 and y = 2")
    
    # Plot the solution for y(0) = 0.5
    sol_half = solve_ivp(dy_dt, [0, 10], [0.5], t_eval=np.linspace(0, 10, 1000))
    
    plt.figure(figsize=(10, 6))
    plt.plot(sol_half.t, sol_half.y[0], 'b-', linewidth=2, label='y(0) = 0.5')
    plt.axhline(y=0, color='red', linestyle='--', alpha=0.7, label='Equilibrium y = 0')
    plt.axhline(y=2, color='green', linestyle='--', alpha=0.7, label='Equilibrium y = 2')
    plt.axhline(y=-1, color='orange', linestyle='--', alpha=0.7, label='Equilibrium y = -1')
    plt.xlabel('t')
    plt.ylabel('y')
    plt.title('Solution for y(0) = 0.5')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.ylim(-1.5, 3)
    plt.show()

def main():
    """
    Main function to run all parts of Exercise 1
    """
    print("Exercise 1: Analysis of dy/dt = y(y-2)(y+1)")
    print("=" * 50)
    
    # Part (a): Direction field and solution curves
    print("\nPart (a): Direction field and solution curves")
    print("Plotting direction field and several solution curves...")
    plot_direction_field_and_solutions()
    
    # Part (b): Limit analysis
    analyze_limits()
    
    # Part (c): Curve intersections
    analyze_curve_intersections()
    
    # Part (d): Analysis for y(0) = 0.5
    analyze_y0_half()
    
    print("\n" + "=" * 50)
    print("Exercise 1 analysis complete!")

if __name__ == "__main__":
    main()
