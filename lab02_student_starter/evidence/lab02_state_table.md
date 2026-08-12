# Lab 02 State Table

Complete the **prediction** columns before running the scenario.

Configuration: `player_speed=100.0`, `max_dt=0.05`, initial player `(480, 504)`.

| Step | Input and `dt` | Predicted tick / elapsed / x / y | Calculation | Observed result | Difference and correction |
|---:|---|---|---|---|---|
| 1 | right, 0.05 |1 / 0.05 / 485.0 / 504.0 |tick=1, elapsed=0.05, dx=100.0*0.05=5.0, x=480+5.0 | | |
| 2 | right + up, 0.05 |2 / 0.1 / 485.3.536 / 504.3.536 |tick=1, elapsed=0.05, dx=100.0*0.05/1.414=3.536 , dy=100.0*0.05/1.414 , x=485.0+3.536=485.3.536 , y=504.0+3.536=504.3.536| | |
| 3 | left + right, 0.05 |3 / 0.15 / 485.3.536 / 504.3.536 |tick=1, elapsed=0.05, dx=100.0*0.05=5 , x=485.3.536+5-5=485.3.536| | |
| 4 | neutral, 0.20 | 4/ 0.2 / 485.3.536 / 504.3.536| 不變| | |

Explain why diagonal input must be normalized:
