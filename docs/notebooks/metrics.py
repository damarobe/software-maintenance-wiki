"""Teaching examples; no external dependencies. Inputs use stated units."""
import math

def availability(uptime, downtime):
    if uptime < 0 or downtime < 0 or uptime + downtime == 0:
        raise ValueError("Durations must be nonnegative with positive total")
    return uptime / (uptime + downtime)

def instability(incoming, outgoing):
    if incoming < 0 or outgoing < 0:
        raise ValueError("Counts must be nonnegative")
    return outgoing / (incoming + outgoing) if incoming + outgoing else None

def carbon_intensity(energy_kwh, grid_g_per_kwh, embodied_g, units):
    if min(energy_kwh, grid_g_per_kwh, embodied_g) < 0 or units <= 0:
        raise ValueError("Nonnegative emissions and positive functional units required")
    return (energy_kwh * grid_g_per_kwh + embodied_g) / units

if __name__ == "__main__":
    print("Availability:", availability(99, 1))
    print("Instability:", instability(8, 2))
    print("SCI gCO2e/transaction:", carbon_intensity(2, 300, 100, 1000))
