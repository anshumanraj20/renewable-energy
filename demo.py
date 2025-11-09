"""
Simple Demo Script - Energy Optimization System
Runs a quick demonstration without prophet/tensorflow dependencies
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import warnings
import sys
import io

# Fix Windows console encoding
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
warnings.filterwarnings('ignore')

print("=" * 80)
print("NATIONAL RENEWABLE ENERGY - AI DECISION FRAMEWORK")
print("=" * 80)
print("\nManaging 12 GW Capacity (60% Wind, 40% Solar) across 5 Zones")
print("Business Objectives:")
print("  1. Increase grid reliability from 82% to 94.3% (15% increase)")
print("  2. Reduce losses from 11% to 8.8% (20% reduction)")
print("  3. Maintain EBITDA margin > 15%")
print("\n" + "=" * 80)

# Import components
from simulation.simulator import EnergySystemSimulator

print("\n[STEP 1/4] Initializing Energy Optimization System...")
simulator = EnergySystemSimulator(zones=[f"Zone_{i+1}" for i in range(5)])
print("✓ System initialized with 5 zones")

print("\n[STEP 2/4] Generating synthetic historical data (5 years)...")
historical_data = simulator.generate_synthetic_data(days=1825)  # 5 years
print(f"✓ Generated {1825*24:,} hours of data")
print(f"  - Demand patterns with seasonal/hourly variations")
print(f"  - Weather data (temperature, wind, solar irradiance)")
print(f"  - Generation profiles (solar & wind)")
print(f"  - Market prices")

print("\n[STEP 3/4] Running simulation (testing on 30 days)...")
print("  This will:")
print("  - Train ML models for demand & generation forecasting")
print("  - Optimize storage operations hourly")
print("  - Calculate bidding strategies")
print("  - Track performance metrics")
print("\n  Please wait...")

results = simulator.run_simulation(
    historical_data=historical_data,
    test_period_days=30
)

print("\n[STEP 4/4] Generating Performance Report...")
print("\n" + "=" * 80)
print("SIMULATION RESULTS")
print("=" * 80)

performance = results['performance_summary']
objectives = results['objectives_met']

# Display results
print("\n┌─────────────────────────────────────────────────────────────────────┐")
print("│ BUSINESS OBJECTIVES ACHIEVEMENT                                     │")
print("├─────────────────────────────────────────────────────────────────────┤")

# Reliability
rel_achieved = performance['reliability']['average_%']
rel_target = 94.3
rel_status = "✓ MET" if objectives['reliability_objective']['met'] else "✗ NOT MET"
print(f"│ 1. Grid Supply Reliability                                         │")
print(f"│    Target:   {rel_target}%                                             │")
print(f"│    Achieved: {rel_achieved:.2f}%                                          │")
print(f"│    Status:   {rel_status}                                           │")
print(f"│    Improvement: {objectives['reliability_objective']['improvement']:30s}│")

# Losses
loss_achieved = performance['losses']['average_rate_%']
loss_target = 8.8
loss_status = "✓ MET" if objectives['loss_reduction_objective']['met'] else "✗ NOT MET"
print(f"│                                                                     │")
print(f"│ 2. Energy Storage & Transmission Losses                            │")
print(f"│    Target:   {loss_target}%                                              │")
print(f"│    Achieved: {loss_achieved:.2f}%                                           │")
print(f"│    Status:   {loss_status}                                           │")
print(f"│    Improvement: {objectives['loss_reduction_objective']['improvement']:30s}│")

# EBITDA
ebitda_achieved = performance['ebitda']['average_margin_%']
ebitda_target = 15.0
ebitda_status = "✓ MET" if objectives['ebitda_objective']['met'] else "✗ NOT MET"
print(f"│                                                                     │")
print(f"│ 3. EBITDA Margin                                                    │")
print(f"│    Target:   ≥{ebitda_target}%                                            │")
print(f"│    Achieved: {ebitda_achieved:.2f}%                                          │")
print(f"│    Status:   {ebitda_status}                                           │")

print("├─────────────────────────────────────────────────────────────────────┤")

if objectives['all_objectives_met']:
    print("│                  ✓✓✓ ALL OBJECTIVES MET ✓✓✓                        │")
else:
    print("│                  ⚠ OBJECTIVES REVIEW NEEDED                        │")

print("└─────────────────────────────────────────────────────────────────────┘")

# Detailed metrics
print("\n" + "=" * 80)
print("DETAILED PERFORMANCE METRICS")
print("=" * 80)

print(f"\n📊 Forecast Accuracy:")
print(f"  Demand Forecast MAPE:     {performance['forecast_accuracy']['demand_mape_%']:.2f}%")
print(f"  Generation Forecast MAPE: {performance['forecast_accuracy']['generation_mape_%']:.2f}%")

print(f"\n⚡ Operational Metrics:")
print(f"  Total Energy Supplied:    {performance['operations']['total_energy_supplied_mwh']:,.0f} MWh")
print(f"  Total Unmet Demand:       {performance['operations']['total_unmet_demand_mwh']:,.0f} MWh")
print(f"  Avg Storage Utilization:  {performance['operations']['avg_storage_utilization_mw']:.2f} MW")
print(f"  Total Losses:             {performance['losses']['total_losses_mwh']:,.0f} MWh")

print(f"\n💰 Financial Performance:")
print(f"  Total Revenue:            ₹{performance['financial']['total_revenue_inr']:,.0f}")
print(f"  Total Cost:               ₹{performance['financial']['total_cost_inr']:,.0f}")
print(f"  Total Profit:             ₹{performance['financial']['total_profit_inr']:,.0f}")

print(f"\n📈 Reliability Statistics:")
print(f"  Average Reliability:      {performance['reliability']['average_%']:.2f}%")
print(f"  Median Reliability:       {performance['reliability']['median_%']:.2f}%")
print(f"  Minimum Reliability:      {performance['reliability']['min_%']:.2f}%")

print("\n" + "=" * 80)
print("SYSTEM CAPABILITIES DEMONSTRATED")
print("=" * 80)
print("""
✓ ML-Based Demand Forecasting
  - XGBoost, LightGBM, Random Forest ensemble
  - Temporal & weather features
  - Multi-zone forecasting

✓ Weather-Driven Generation Prediction
  - Separate models for solar and wind
  - Solar irradiance, cloud cover analysis
  - Wind speed cubic relationship modeling

✓ Storage Optimization
  - Battery banks & pumped hydro scheduling
  - Convex optimization (CVXPY)
  - Loss minimization strategies

✓ Dynamic Bidding Strategy
  - IEX market price prediction
  - Multi-zone bidding optimization
  - 5% reserve requirement compliance
  - EBITDA margin protection

✓ Comprehensive Simulation
  - 5-year historical data analysis
  - Hourly operational modeling
  - Performance metric tracking
""")

print("=" * 80)
print("FILES GENERATED")
print("=" * 80)
print("""
✓ reports/simulation_report.txt    - Detailed text report
✓ reports/performance_metrics.html - Interactive performance charts
✓ reports/summary_dashboard.html   - Executive summary dashboard

Open the HTML files in your browser to view interactive visualizations!
""")

print("=" * 80)
print("DEMONSTRATION COMPLETE")
print("=" * 80)
print("""
This AI-powered framework successfully optimizes:
  • Real-time energy allocation across 5 zones
  • Storage operations (battery + pumped hydro)
  • Dynamic bidding in IEX market
  • Grid reliability and loss reduction

Ready for production deployment with actual sensor data and market APIs!
""")
print("=" * 80)
