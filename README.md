# National Renewable Energy - AI Decision Framework

## Overview
AI-powered decision framework for real-time energy allocation, storage optimization, and dynamic bidding for a renewable energy provider managing 12 GW capacity (60% wind, 40% solar) across five zones.

## Business Objectives
- **15% increase in grid supply reliability** (current: 82%)
- **20% reduction in storage/transmission losses** (current: 11%)
- **Maintain EBITDA margins above 15%** despite market fluctuations

## Solution Components

### 1. Demand Forecasting
- ML-based regional demand prediction using historical patterns
- Weather-integrated forecasting models
- Hourly prediction aligned with IEX bidding windows

### 2. Generation Prediction
- Weather-driven solar and wind generation forecasting
- Real-time variance adjustment
- Zone-specific capacity modeling

### 3. Storage Optimization
- Battery bank and pumped hydro utilization optimization
- Charge-discharge scheduling based on demand-supply gaps
- Loss minimization strategies

### 4. Dynamic Bidding Strategy
- Market price prediction within ±20% tolerance
- Optimal bid pricing considering 5% reserve requirements
- Multi-region arbitrage opportunities

### 5. Simulation Framework
- Scenario testing with 5 years of historical data
- Economic feasibility analysis
- Performance metrics tracking

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```python
from energy_optimizer import EnergyOptimizationSystem

# Initialize system
optimizer = EnergyOptimizationSystem()

# Run optimization
results = optimizer.optimize_energy_allocation()

# Generate report
optimizer.generate_report()
```

## Project Structure
```
.
├── data/                      # Historical data
├── models/                    # ML models
│   ├── demand_forecaster.py
│   ├── generation_predictor.py
│   └── price_predictor.py
├── optimization/              # Optimization algorithms
│   ├── storage_optimizer.py
│   └── bidding_strategy.py
├── simulation/                # Scenario testing
│   └── simulator.py
├── utils/                     # Helper functions
│   └── data_processor.py
├── visualization/             # Reporting & viz
│   └── dashboard.py
└── energy_optimizer.py        # Main system
```

## Key Features
- Real-time decision making aligned with IEX hourly windows
- Multi-objective optimization balancing reliability, losses, and profitability
- Scalable architecture for 12 GW capacity management
- Comprehensive simulation and validation framework
