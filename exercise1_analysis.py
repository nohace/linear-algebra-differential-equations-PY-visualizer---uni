import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

def dy_dt(t, y):
    return y * (y - 2) * (y + 1)

def analyze_equilibrium_points():
    print("Equilibrium points: y = -1, y = 0, y = 2")
    print("y = -1: unstable, y = 0: stable, y = 2: unstable")

def part_a_direction_field():
    print("Part (a): Direction field and solution curves")
    
    t = np.linspace(0, 5, 20)
    y = np.linspace(-2, 4, 20)
    T, Y = np.meshgrid(t, y)
    
    dY_dt = Y * (Y - 2) * (Y + 1)
    dT_dt = np.ones_like(dY_dt)
    
    magnitude = np.sqrt(dT_dt**2 + dY_dt**2)
    dT_dt = dT_dt / magnitude
    dY_dt = dY_dt / magnitude
    
    plt.figure(figsize=(12, 8))
    plt.quiver(T, Y, dT_dt, dY_dt, alpha=0.6, color='lightblue', scale=20)
    
    equilibrium_points = [-1, 0, 2]
    colors = ['red', 'green', 'red']
    for i, eq_point in enumerate(equilibrium_points):
        plt.axhline(y=eq_point, color=colors[i], linestyle='--', alpha=0.7, 
                   linewidth=2, label=f'Equilibrium y = {eq_point}')
    
    initial_conditions = [-1.5, -0.5, 0.5, 1.5, 2.5, 3.5]
    colors_sol = ['purple', 'green', 'orange', 'brown', 'pink', 'gray']
    
    for i, y0 in enumerate(initial_conditions):
        try:
            sol = solve_ivp(dy_dt, [0, 5], [y0], t_eval=np.linspace(0, 5, 100))
            plt.plot(sol.t, sol.y[0], color=colors_sol[i], linewidth=2, 
                    label=f'y(0) = {y0}')
        except:
            t_short = np.linspace(0, 2, 50)
            sol = solve_ivp(dy_dt, [0, 2], [y0], t_eval=t_short)
            plt.plot(sol.t, sol.y[0], color=colors_sol[i], linewidth=2, 
                    label=f'y(0) = {y0}')
    
    plt.xlabel('t')
    plt.ylabel('y')
    plt.title('Direction Field and Solution Curves for dy/dt = y(y-2)(y+1)')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.xlim(0, 5)
    plt.ylim(-2, 4)
    plt.show()

def part_b_limit_analysis():
    print("Part (b): Limit analysis")
    
    sol_19 = solve_ivp(dy_dt, [0, 10], [1.9], t_eval=np.linspace(0, 10, 1000))
    limit_19 = sol_19.y[0][-1]
    print(f"y(0) = 1.9 -> {limit_19:.6f} (approaches 0)")
    
    sol_21 = solve_ivp(dy_dt, [0, 5], [2.1], t_eval=np.linspace(0, 5, 1000))
    limit_21 = sol_21.y[0][-1]
    print(f"y(0) = 2.1 -> {limit_21:.6f} (grows to infinity)")
    
    plt.figure(figsize=(10, 6))
    plt.plot(sol_19.t, sol_19.y[0], 'b-', linewidth=2, label='y(0) = 1.9')
    plt.plot(sol_21.t, sol_21.y[0], 'r-', linewidth=2, label='y(0) = 2.1')
    plt.axhline(y=0, color='green', linestyle='--', alpha=0.7, label='Equilibrium y = 0')
    plt.axhline(y=2, color='red', linestyle='--', alpha=0.7, label='Equilibrium y = 2')
    plt.xlabel('t')
    plt.ylabel('y')
    plt.title('Solutions for y(0) = 1.9 and y(0) = 2.1')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()

def part_c_curve_intersections():
    print("Part (c): Do solution curves cross?")
    print("No - uniqueness theorem prevents crossing")

def part_d_y0_half_analysis():
    print("Part (d): Can y(0) = 0.5 reach y = -1?")
    print("No - solution approaches y = 0, can't cross equilibrium")
    
    sol_half = solve_ivp(dy_dt, [0, 10], [0.5], t_eval=np.linspace(0, 10, 1000))
    
    plt.figure(figsize=(10, 6))
    plt.plot(sol_half.t, sol_half.y[0], 'b-', linewidth=2, label='y(0) = 0.5')
    plt.axhline(y=0, color='green', linestyle='--', alpha=0.7, label='Equilibrium y = 0')
    plt.axhline(y=2, color='red', linestyle='--', alpha=0.7, label='Equilibrium y = 2')
    plt.axhline(y=-1, color='orange', linestyle='--', alpha=0.7, label='Equilibrium y = -1')
    plt.xlabel('t')
    plt.ylabel('y')
    plt.title('Solution for y(0) = 0.5')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.ylim(-1.5, 3)
    plt.show()

def main():
    print("Exercise 1")
    
    analyze_equilibrium_points()
    part_a_direction_field()
    part_b_limit_analysis()
    part_c_curve_intersections()
    part_d_y0_half_analysis()
    
    print("yippie")

if __name__ == "__main__":
    main()
