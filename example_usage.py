"""
Example Usage and Quick Start Guide
Demonstrates how to use the Energy Optimization System
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from energy_optimizer import EnergyOptimizationSystem


def example_1_simple_optimization():
    """
    Example 1: Run a simple optimization for the next 24 hours
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 1: Simple 24-Hour Optimization")
    print("=" * 80 + "\n")

    # Initialize system
    system = EnergyOptimizationSystem()

    # Prepare sample current data (in production, this would come from sensors/APIs)
    zones = [f"Zone_{i+1}" for i in range(5)]
    current_data = {}

    for zone in zones:
        # Generate 48 hours of recent data (needed for lag features)
        timestamps = pd.date_range(
            start=datetime.now() - timedelta(hours=48),
            periods=48,
            freq='H'
        )

        # Sample data (replace with actual sensor data in production)
        current_data[zone] = pd.DataFrame({
            'timestamp': timestamps,
            'demand': np.random.uniform(800, 1200, 48),
            'temperature': np.random.uniform(20, 35, 48),
            'wind_speed': np.random.uniform(3, 15, 48),
            'cloud_cover': np.random.uniform(20, 60, 48),
            'irradiance': np.random.uniform(0, 900, 48),
            'price': np.random.uniform(2500, 4500, 48),
            'solar_generation': np.random.uniform(200, 400, 48),
            'wind_generation': np.random.uniform(300, 600, 48),
            'total_generation': np.random.uniform(500, 1000, 48)
        })

    # Run optimization
    results = system.optimize_energy_allocation(
        current_data=current_data,
        horizon_hours=24
    )

    print("\n✓ Optimization complete. Results available in 'results' dictionary.")
    print("  Keys: forecasts, storage_schedule, bidding_strategy, metrics")


def example_2_full_simulation():
    """
    Example 2: Run full simulation with synthetic data
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 2: Full System Simulation (365 days)")
    print("=" * 80 + "\n")

    # Initialize system
    system = EnergyOptimizationSystem()

    # Run simulation for 1 year
    results = system.run_simulation(
        days=365,
        use_synthetic_data=True
    )

    # Access results
    performance = results['performance_summary']
    objectives = results['objectives_met']

    print("\n" + "=" * 80)
    print("KEY RESULTS:")
    print("=" * 80)
    print(f"\nReliability: {performance['reliability']['average_%']:.2f}%")
    print(f"  Target: {performance['reliability']['target_%']}%")
    print(f"  Status: {'✓ ACHIEVED' if objectives['reliability_objective']['met'] else '✗ NOT MET'}")

    print(f"\nLoss Rate: {performance['losses']['average_rate_%']:.2f}%")
    print(f"  Target: {performance['losses']['target_rate_%']}%")
    print(f"  Status: {'✓ ACHIEVED' if objectives['loss_reduction_objective']['met'] else '✗ NOT MET'}")

    print(f"\nEBITDA Margin: {performance['ebitda']['average_margin_%']:.2f}%")
    print(f"  Target: {performance['ebitda']['target_%']}%")
    print(f"  Status: {'✓ ACHIEVED' if objectives['ebitda_objective']['met'] else '✗ NOT MET'}")

    print(f"\n{'=' * 80}")
    print(f"OVERALL: {'✓ ALL OBJECTIVES MET' if objectives['all_objectives_met'] else '⚠ REVIEW NEEDED'}")
    print(f"{'=' * 80}\n")


def example_3_component_testing():
    """
    Example 3: Test individual components
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 3: Testing Individual Components")
    print("=" * 80 + "\n")

    from models.demand_forecaster import DemandForecaster
    from models.generation_predictor import GenerationPredictor
    from optimization.storage_optimizer import StorageOptimizer
    from optimization.bidding_strategy import BiddingStrategy

    # Test Demand Forecaster
    print("Testing Demand Forecaster...")
    forecaster = DemandForecaster(zones=['Zone_1'])

    # Create sample training data
    timestamps = pd.date_range(start='2024-01-01', periods=1000, freq='H')
    sample_data = pd.DataFrame({
        'timestamp': timestamps,
        'demand': 1000 + 200 * np.sin(np.arange(1000) * 2 * np.pi / 24) + np.random.randn(1000) * 50,
        'temperature': 25 + 5 * np.sin(np.arange(1000) * 2 * np.pi / 24) + np.random.randn(1000) * 2,
        'humidity': 60 + np.random.randn(1000) * 10
    })

    metrics = forecaster.train(sample_data, zone='Zone_1', target_col='demand')
    print(f"  Training MAPE: {metrics['xgboost']['MAPE']:.2f}%")
    print("  ✓ Demand forecaster working\n")

    # Test Generation Predictor
    print("Testing Generation Predictor...")
    gen_predictor = GenerationPredictor(zones=['Zone_1'])

    sample_weather = pd.DataFrame({
        'timestamp': timestamps,
        'temperature': 25 + 5 * np.sin(np.arange(1000) * 2 * np.pi / 24),
        'wind_speed': 8 + 3 * np.cos(np.arange(1000) * 2 * np.pi / 24),
        'cloud_cover': 30 + np.random.randn(1000) * 10,
        'irradiance': np.maximum(0, 800 * np.sin(np.arange(1000) * np.pi / 24)),
        'solar_generation': np.random.uniform(100, 300, 1000),
        'wind_generation': np.random.uniform(200, 500, 1000)
    })

    gen_metrics = gen_predictor.train(sample_weather, zone='Zone_1', gen_type='solar', target_col='solar_generation')
    print(f"  Solar prediction MAPE: {gen_metrics['MAPE']:.2f}%")
    print("  ✓ Generation predictor working\n")

    # Test Storage Optimizer
    print("Testing Storage Optimizer...")
    optimizer = StorageOptimizer()

    storage_result = optimizer.optimize_storage_schedule(
        demand_forecast=np.array([1000, 1100, 1200, 1300, 1200]),
        generation_forecast=np.array([900, 950, 1000, 1100, 1150]),
        price_forecast=np.array([3000, 3200, 3500, 3800, 3600]),
        horizon_hours=5
    )

    print(f"  Optimization status: {storage_result['status']}")
    print("  ✓ Storage optimizer working\n")

    # Test Bidding Strategy
    print("Testing Bidding Strategy...")
    bidder = BiddingStrategy()

    bid = bidder.calculate_bid_price(
        available_capacity_mw=500,
        generation_cost=2700,
        predicted_market_price=3500,
        demand_level='medium'
    )

    print(f"  Bid price: ₹{bid['bid_price_inr_per_mwh']:.2f}/MWh")
    print(f"  Bid quantity: {bid['bid_quantity_mw']:.2f} MW")
    print(f"  Expected EBITDA: {bid['expected_ebitda_margin_%']:.2f}%")
    print("  ✓ Bidding strategy working\n")


def example_4_custom_scenario():
    """
    Example 4: Run custom scenario analysis
    """
    print("\n" + "=" * 80)
    print("EXAMPLE 4: Custom Scenario Analysis")
    print("=" * 80 + "\n")

    from simulation.simulator import EnergySystemSimulator

    simulator = EnergySystemSimulator()

    print("Scenario: High demand + Low wind conditions")
    print("\nGenerating scenario data...")

    # Generate data with specific conditions
    historical_data = simulator.generate_synthetic_data(days=90)

    # Modify data to create high-demand, low-wind scenario
    for zone, df in historical_data.items():
        # Increase demand by 20%
        df['demand'] = df['demand'] * 1.2

        # Reduce wind by 30%
        df['wind_generation'] = df['wind_generation'] * 0.7
        df['total_generation'] = df['solar_generation'] + df['wind_generation']

    print("Running simulation on scenario...")
    results = simulator.run_simulation(
        historical_data=historical_data,
        test_period_days=30
    )

    print("\nScenario Results:")
    perf = results['performance_summary']
    print(f"  Reliability: {perf['reliability']['average_%']:.2f}%")
    print(f"  Loss Rate: {perf['losses']['average_rate_%']:.2f}%")
    print(f"  EBITDA Margin: {perf['ebitda']['average_margin_%']:.2f}%")
    print(f"  Unmet Demand: {perf['operations']['total_unmet_demand_mwh']:,.0f} MWh")


if __name__ == "__main__":
    print("\n" + "=" * 80)
    print("ENERGY OPTIMIZATION SYSTEM - EXAMPLE USAGE")
    print("=" * 80)

    # Run examples
    print("\nSelect example to run:")
    print("1. Simple 24-hour optimization")
    print("2. Full system simulation (365 days)")
    print("3. Component testing")
    print("4. Custom scenario analysis")
    print("5. Run all examples")

    choice = input("\nEnter choice (1-5): ").strip()

    if choice == '1':
        example_1_simple_optimization()
    elif choice == '2':
        example_2_full_simulation()
    elif choice == '3':
        example_3_component_testing()
    elif choice == '4':
        example_4_custom_scenario()
    elif choice == '5':
        example_1_simple_optimization()
        example_2_full_simulation()
        example_3_component_testing()
        example_4_custom_scenario()
    else:
        print("Invalid choice. Running Example 1 by default...")
        example_1_simple_optimization()

    print("\n" + "=" * 80)
    print("EXAMPLES COMPLETE")
    print("=" * 80)
    print("\nFor more information, see README.md")
