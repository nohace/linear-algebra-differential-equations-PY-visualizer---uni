import numpy as np
from scipy.integrate import solve_ivp

def dy_dt(t, y):
    return y * (y - 2) * (y + 1)

def test_equilibrium_points():
    equilibrium_points = [-1, 0, 2]
    for eq_point in equilibrium_points:
        result = dy_dt(0, eq_point)
        assert abs(result) < 1e-10, f"Point {eq_point} should be an equilibrium point"
    print("Equilibrium points: OK")

def test_solution_behavior():
    sol_19 = solve_ivp(dy_dt, [0, 10], [1.9], t_eval=np.linspace(0, 10, 1000))
    final_value_19 = sol_19.y[0][-1]
    assert abs(final_value_19) < 0.01, "Solution should approach y = 0"
    
    sol_half = solve_ivp(dy_dt, [0, 10], [0.5], t_eval=np.linspace(0, 10, 1000))
    final_value_half = sol_half.y[0][-1]
    assert abs(final_value_half) < 0.01, "Solution should approach y = 0"
    
    print("Solution behavior: OK")

if __name__ == "__main__":
    print("Testing Exercise 1...")
    test_equilibrium_points()
    test_solution_behavior()
    print("All tests passed!")
