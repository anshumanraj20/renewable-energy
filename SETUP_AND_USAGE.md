# Energy Optimization System - Setup and Usage Guide

## Table of Contents

1. [System Requirements](#system-requirements)
2. [Installation](#installation)
3. [Project Structure](#project-structure)
4. [Running the System](#running-the-system)
5. [Different Execution Modes](#different-execution-modes)
6. [Output Files](#output-files)
7. [Troubleshooting](#troubleshooting)
8. [API Reference](#api-reference)

---

## 1. System Requirements

### Minimum Requirements

- **Operating System:** Windows 10+, macOS 10.14+, or Linux (Ubuntu 18.04+)
- **Python Version:** 3.9 or higher
- **RAM:** 4 GB minimum, 8 GB recommended
- **Disk Space:** 2 GB free space
- **Processor:** Dual-core processor (Quad-core recommended)

### Python Version Check

```bash
python --version
# Should output: Python 3.9.x or higher
```

If you don't have Python installed, download it from [python.org](https://www.python.org/downloads/)

---

## 2. Installation

### Step 1: Clone or Download the Repository

```bash
cd C:\Users\pp700\OneDrive\Desktop
cd naukari
```

### Step 2: Create a Virtual Environment (Recommended)

**On Windows:**
```bash
python -m venv env
env\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv env
source env/bin/activate
```

You should see `(env)` prefix in your terminal.

### Step 3: Install Required Packages

**Option A: Using requirements.txt (if available)**
```bash
pip install -r requirements.txt
```

**Option B: Manual Installation**
```bash
# Core ML Libraries
pip install numpy pandas scikit-learn

# Gradient Boosting
pip install xgboost lightgbm

# Optimization
pip install cvxpy

# Visualization
pip install plotly matplotlib seaborn

# Utilities
pip install jupyter ipython
```

### Step 4: Verify Installation

```bash
python -c "import xgboost, lightgbm, cvxpy; print('All packages installed successfully!')"
```

If no errors appear, installation is successful!

---

## 3. Project Structure

```
naukari/
│
├── models/                          # ML Forecasting Models
│   ├── demand_forecaster.py        # Demand prediction ensemble
│   └── generation_predictor.py     # Solar & wind generation models
│
├── optimization/                    # Optimization Algorithms
│   ├── storage_optimizer.py        # Battery & hydro scheduling
│   └── bidding_strategy.py         # IEX market bidding logic
│
├── simulation/                      # Testing & Validation
│   └── simulator.py                # Full system simulation
│
├── visualization/                   # Reporting & Dashboards
│   └── dashboard.py                # HTML report generation
│
├── reports/                         # Generated Output Files
│   ├── simulation_report.txt       # Text summary
│   ├── performance_metrics.html    # Interactive charts
│   └── summary_dashboard.html      # Executive dashboard
│
├── energy_optimizer.py             # Main system entry point
├── demo.py                         # Full demo (30 days)
├── quick_demo.py                   # Quick demo (7 days)
├── fast_demo.py                    # Ultra-fast demo (3 days)
├── example_usage.py                # API usage examples
│
├── STRATEGY.md                     # Technical strategy document
├── SETUP_AND_USAGE.md             # This file
└── README.md                       # Project overview
```

---

## 4. Running the System

### Quick Start (Recommended for First-Time Users)

**Option 1: Ultra-Fast Demo (3 days, ~1 minute)**
```bash
python fast_demo.py
```

**Option 2: Quick Demo (7 days, ~2 minutes)**
```bash
python quick_demo.py
```

**Option 3: Full Demo (30 days, ~5 minutes)**
```bash
python demo.py
```

**Option 4: Main System with Quick Mode (7 days)**
```bash
python energy_optimizer.py --quick
```

**Option 5: Main System with Full Year (365 days, ~30-60 minutes)**
```bash
python energy_optimizer.py
```

---

## 5. Different Execution Modes

### 5.1 Command-Line Arguments

The main system (`energy_optimizer.py`) supports command-line arguments:

```bash
# Quick test (7 days)
python energy_optimizer.py --quick

# Full simulation (365 days) - default behavior
python energy_optimizer.py
```

### 5.2 Demo Scripts Comparison

| Script | Test Days | Hours Simulated | Runtime | Best For |
|--------|-----------|----------------|---------|----------|
| `fast_demo.py` | 3 | 72 | ~1 min | Quick validation |
| `quick_demo.py` | 7 | 168 | ~2 min | Testing changes |
| `demo.py` | 30 | 720 | ~5 min | Full presentation |
| `energy_optimizer.py --quick` | 7 | 168 | ~2 min | Development |
| `energy_optimizer.py` | 365 | 8,760 | ~60 min | Production analysis |

### 5.3 Programmatic Usage

You can also use the system as a Python module:

```python
from energy_optimizer import EnergyOptimizationSystem

# Initialize system
system = EnergyOptimizationSystem(zones=["Zone_1", "Zone_2", "Zone_3"])

# Run simulation
results = system.run_simulation(days=30, use_synthetic_data=True)

# Access results
performance = results['performance_summary']
print(f"Reliability: {performance['reliability']['average_%']:.2f}%")
print(f"Loss Rate: {performance['losses']['average_rate_%']:.2f}%")
print(f"EBITDA: {performance['ebitda']['average_margin_%']:.2f}%")
```

### 5.4 Custom Configuration

**Example: Custom Zone Configuration**

```python
from energy_optimizer import EnergyOptimizationSystem

# Define custom zones
custom_zones = ["North", "South", "East", "West", "Central"]

# Initialize with custom zones
system = EnergyOptimizationSystem(zones=custom_zones)

# Generate custom data
from simulation.simulator import EnergySystemSimulator
simulator = EnergySystemSimulator(zones=custom_zones)
data = simulator.generate_synthetic_data(days=90)

# Run custom simulation
results = simulator.run_simulation(
    historical_data=data,
    test_period_days=30
)
```

---

## 6. Output Files

### 6.1 Generated Reports

After running any simulation, the following files are created in the `reports/` directory:

#### 1. **simulation_report.txt**
- Plain text comprehensive report
- Business objectives achievement status
- Detailed performance metrics
- Financial summary

**Location:** `reports/simulation_report.txt`

**Example Content:**
```
================================================================================
ENERGY OPTIMIZATION SYSTEM - SIMULATION REPORT
================================================================================

BUSINESS OBJECTIVES ACHIEVEMENT
--------------------------------------------------------------------------------

1. Grid Supply Reliability:
   Target: 94.3%
   Achieved: 92.42%
   Status: [X] NOT MET
   +10.42% from baseline (82%)

...
```

#### 2. **performance_metrics.html**
- Interactive performance charts
- Time-series graphs for all metrics
- Demand vs. generation plots
- Loss analysis visualizations

**Location:** `reports/performance_metrics.html`

**To View:** Open in any web browser (Chrome, Firefox, Edge, Safari)

#### 3. **summary_dashboard.html**
- Executive summary dashboard
- Key metrics at a glance
- Objective achievement indicators
- Financial performance summary

**Location:** `reports/summary_dashboard.html`

**To View:** Open in any web browser

### 6.2 Console Output

During execution, you'll see progress updates:

```
Initializing Energy Optimization System...
Managing 5 zones with 12 GW capacity (60% wind, 40% solar)
[OK] System initialized successfully

Running QUICK TEST simulation (7 days)...

================================================================================
STARTING COMPREHENSIVE SIMULATION
================================================================================

Training ML models...
  - Training demand forecasters...
  - Training generation predictors...
  - Training price predictor...

Running hourly simulation...
  Progress: 24/168 hours (14.3%) - Day 1
  Progress: 48/168 hours (28.6%) - Day 2
  ...
```

### 6.3 Programmatic Access to Results

```python
# Results dictionary structure
results = {
    'simulation_results': pd.DataFrame,  # Hour-by-hour data
    'performance_summary': {
        'reliability': {
            'average_%': float,
            'median_%': float,
            'min_%': float,
            'achieved': bool
        },
        'losses': {
            'average_rate_%': float,
            'total_losses_mwh': float,
            'achieved': bool
        },
        'ebitda': {
            'average_margin_%': float,
            'median_margin_%': float,
            'achieved': bool
        },
        'forecast_accuracy': {
            'demand_mape_%': float,
            'generation_mape_%': float
        },
        'financial': {
            'total_revenue_inr': float,
            'total_cost_inr': float,
            'total_profit_inr': float
        }
    },
    'objectives_met': {
        'reliability_objective': {...},
        'loss_reduction_objective': {...},
        'ebitda_objective': {...},
        'all_objectives_met': bool
    }
}
```

---

## 7. Troubleshooting

### Common Issues and Solutions

#### Issue 1: ImportError for packages

**Error:**
```
ModuleNotFoundError: No module named 'xgboost'
```

**Solution:**
```bash
# Activate virtual environment first
env\Scripts\activate  # Windows
source env/bin/activate  # macOS/Linux

# Install missing package
pip install xgboost
```

#### Issue 2: UnicodeEncodeError on Windows

**Error:**
```
UnicodeEncodeError: 'charmap' codec can't encode character
```

**Solution:** This should be fixed in the current version. If you still see it:
```bash
# Set environment variable before running
set PYTHONIOENCODING=utf-8
python energy_optimizer.py --quick
```

Or use the demo files which have encoding fixes built-in.

#### Issue 3: CVXPY Solver Errors

**Error:**
```
SolverError: Solver 'ECOS' failed
```

**Solution:**
```bash
# Install additional solvers
pip install cvxpy[CBC,GLPK]

# Or update CVXPY
pip install --upgrade cvxpy
```

#### Issue 4: Out of Memory

**Error:**
```
MemoryError: Unable to allocate array
```

**Solution:**
- Use shorter simulation periods: `--quick` or `fast_demo.py`
- Reduce number of zones
- Close other applications
- Increase virtual memory/swap space

#### Issue 5: Slow Performance

**Symptoms:** Simulation takes too long

**Solutions:**
1. Use `--quick` flag for testing: `python energy_optimizer.py --quick`
2. Use `fast_demo.py` for quickest results
3. Reduce test period in code:
   ```python
   results = system.run_simulation(days=7, use_synthetic_data=True)
   ```

#### Issue 6: Reports Not Generated

**Solution:**
```bash
# Create reports directory manually
mkdir reports

# Or in Python
import os
os.makedirs('reports', exist_ok=True)
```

---

## 8. API Reference

### 8.1 EnergyOptimizationSystem Class

**Import:**
```python
from energy_optimizer import EnergyOptimizationSystem
```

**Initialization:**
```python
system = EnergyOptimizationSystem(zones=None)
```

**Parameters:**
- `zones` (list, optional): List of zone names. Default: `['Zone_1', ..., 'Zone_5']`

**Methods:**

#### optimize_energy_allocation()
```python
results = system.optimize_energy_allocation(
    current_data,
    horizon_hours=24
)
```

**Parameters:**
- `current_data` (dict): Current data for all zones
- `horizon_hours` (int): Optimization horizon in hours (default: 24)

**Returns:** Dictionary with optimization results

#### run_simulation()
```python
results = system.run_simulation(
    days=365,
    use_synthetic_data=True
)
```

**Parameters:**
- `days` (int): Number of days to simulate (default: 365)
- `use_synthetic_data` (bool): Use synthetic data (default: True)

**Returns:** Dictionary with simulation results

### 8.2 EnergySystemSimulator Class

**Import:**
```python
from simulation.simulator import EnergySystemSimulator
```

**Initialization:**
```python
simulator = EnergySystemSimulator(
    zones=['Zone_1', 'Zone_2'],
    simulation_start_date='2020-01-01',
    simulation_end_date='2024-12-31'
)
```

**Methods:**

#### generate_synthetic_data()
```python
data = simulator.generate_synthetic_data(days=365)
```

**Returns:** Dictionary with synthetic data for each zone

#### run_simulation()
```python
results = simulator.run_simulation(
    historical_data=data,
    test_period_days=30
)
```

**Returns:** Dictionary with simulation results and performance metrics

---

## 9. Advanced Configuration

### 9.1 Modifying Storage Parameters

Edit `optimization/storage_optimizer.py`:

```python
self.battery_capacity_mwh = 500  # Change battery capacity
self.battery_power_mw = 200      # Change battery power rating
self.battery_efficiency = 0.90   # Change efficiency

self.hydro_capacity_mwh = 2000   # Change hydro capacity
self.hydro_power_mw = 400        # Change hydro power rating
self.hydro_efficiency = 0.80     # Change efficiency
```

### 9.2 Adjusting Generation Capacity

Edit `models/generation_predictor.py`:

```python
# Modify zone capacities in __init__ method
for zone in self.zones:
    self.zone_capacities[zone] = {
        'solar': 1000,  # MW - change as needed
        'wind': 1500    # MW - change as needed
    }
```

### 9.3 Customizing Bidding Strategy

Edit `optimization/bidding_strategy.py`:

```python
# Adjust bidding parameters
base_margin = 0.20  # 20% base margin
reserve_percentage = 0.05  # 5% reserve requirement

# Modify demand multipliers
demand_multipliers = {
    'high': 1.5,
    'medium': 1.2,
    'low': 1.0
}
```

---

## 10. Production Deployment Checklist

- [ ] Install all dependencies
- [ ] Run test simulation successfully (`--quick` mode)
- [ ] Integrate real weather API (replace synthetic data)
- [ ] Connect to IEX market API
- [ ] Set up database for persistence (PostgreSQL/MongoDB)
- [ ] Configure logging and monitoring
- [ ] Set up automated scheduling (cron/Windows Task Scheduler)
- [ ] Implement error notifications (email/SMS)
- [ ] Deploy to production server
- [ ] Set up backup and recovery procedures
- [ ] Document API endpoints for integration
- [ ] Train operations team

---

## 11. Performance Benchmarks

### Typical Execution Times (on Intel i5, 8GB RAM)

| Operation | Time |
|-----------|------|
| Model Training (per zone) | 2-5 seconds |
| Single Hour Optimization | 0.1-0.3 seconds |
| 7-day Simulation (168 hours) | 1-2 minutes |
| 30-day Simulation (720 hours) | 4-8 minutes |
| 365-day Simulation (8,760 hours) | 45-90 minutes |

### Memory Usage

| Configuration | RAM Usage |
|--------------|-----------|
| 3-day simulation | ~500 MB |
| 7-day simulation | ~800 MB |
| 30-day simulation | ~1.5 GB |
| 365-day simulation | ~3-4 GB |

---

## 12. Getting Help

### Documentation
- **Technical Strategy:** See `STRATEGY.md` for mathematical details
- **Project Overview:** See `README.md` for high-level description
- **Code Examples:** See `example_usage.py` for API usage examples

### Community Support
- GitHub Issues: Report bugs or request features
- Email Support: Contact development team
- Documentation: Check inline comments in source code

### Logs and Debugging

Enable verbose logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

---

## 13. Quick Reference Commands

```bash
# Installation
pip install -r requirements.txt

# Quick test (1 minute)
python fast_demo.py

# Standard test (2 minutes)
python energy_optimizer.py --quick

# Full demo (5 minutes)
python demo.py

# Production simulation (60 minutes)
python energy_optimizer.py

# View reports
cd reports
start simulation_report.txt              # Windows
open simulation_report.txt               # macOS
xdg-open simulation_report.txt           # Linux

# Open HTML reports in browser
start performance_metrics.html           # Windows
open performance_metrics.html            # macOS
xdg-open performance_metrics.html        # Linux
```

---

## 14. What to Expect

### Successful Run Indicators

✓ No error messages or warnings
✓ Progress updates appear regularly
✓ Files created in `reports/` directory
✓ Console shows "SIMULATION COMPLETE"
✓ HTML reports open without errors
✓ Performance metrics within reasonable ranges

### Normal Output

```
[OK] System initialized successfully
Running QUICK TEST simulation (7 days)...
Training ML models...
  - Training demand forecasters...
  - Training generation predictors...
Running hourly simulation...
  Progress: 24/168 hours (14.3%) - Day 1
  Progress: 48/168 hours (28.6%) - Day 2
  ...
[OK] HTML report saved to: reports\comprehensive_report.html
SIMULATION COMPLETE
```

---

**Happy Optimizing! 🚀**

---

*Document Version: 1.0*
*Last Updated: 2025*
*For questions or issues, please refer to the troubleshooting section or contact support.*
