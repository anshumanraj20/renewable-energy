"""
Main Energy Optimization System
Integrates all components for real-time energy allocation, storage optimization, and bidding
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Optional
from datetime import datetime, timedelta

from models.demand_forecaster import DemandForecaster
from models.generation_predictor import GenerationPredictor
from optimization.storage_optimizer import StorageOptimizer
from optimization.bidding_strategy import BiddingStrategy
from simulation.simulator import EnergySystemSimulator
from visualization.dashboard import EnergyDashboard


class EnergyOptimizationSystem:
    """
    Main system orchestrating all components for energy optimization

    Objectives:
    - 15% increase in grid supply reliability (82% -> 94.3%)
    - 20% reduction in storage/transmission losses (11% -> 8.8%)
    - Maintain EBITDA margins > 15%
    """

    def __init__(self, zones: List[str] = None):
        """
        Initialize the energy optimization system

        Args:
            zones: List of zone identifiers (default: 5 zones)
        """
        self.zones = zones or [f"Zone_{i+1}" for i in range(5)]

        print("Initializing Energy Optimization System...")
        print(f"Managing {len(self.zones)} zones with 12 GW capacity (60% wind, 40% solar)")

        # Initialize all components
        self.demand_forecaster = DemandForecaster(zones=self.zones)
        self.generation_predictor = GenerationPredictor(zones=self.zones, total_capacity_gw=12.0)
        self.storage_optimizer = StorageOptimizer(zones=self.zones)
        self.bidding_strategy = BiddingStrategy()
        self.dashboard = EnergyDashboard()

        # System state
        self.current_time = None
        self.optimization_history = []

        print("[OK] System initialized successfully\n")

    def optimize_energy_allocation(self,
                                   current_data: Dict[str, pd.DataFrame],
                                   horizon_hours: int = 24) -> Dict:
        """
        Main optimization function - called hourly for IEX bidding windows

        Args:
            current_data: Current data for all zones (demand, weather, etc.)
            horizon_hours: Optimization horizon (default: 24 hours)

        Returns:
            Optimization results with decisions and metrics
        """
        print(f"Running optimization for {horizon_hours}-hour horizon...")

        # Step 1: Demand Forecasting
        print("  1/5 Forecasting demand...")
        demand_forecasts = self.demand_forecaster.predict_all_zones(
            current_data,
            hours_ahead=horizon_hours
        )
        total_demand_forecast = np.sum(list(demand_forecasts.values()), axis=0)

        # Step 2: Generation Forecasting
        print("  2/5 Forecasting generation...")
        generation_forecasts = self.generation_predictor.predict_all_zones(
            current_data,
            hours_ahead=horizon_hours
        )

        total_solar = np.zeros(horizon_hours)
        total_wind = np.zeros(horizon_hours)
        for zone, preds in generation_forecasts.items():
            total_solar += preds['solar']
            total_wind += preds['wind']
        total_generation_forecast = total_solar + total_wind

        # Step 3: Storage Optimization
        print("  3/5 Optimizing storage operations...")

        # Get price forecast (simplified - using historical average)
        avg_price = 3500  # INR/MWh baseline
        price_forecast = np.full(horizon_hours, avg_price)

        storage_schedule = self.storage_optimizer.optimize_storage_schedule(
            demand_forecast=total_demand_forecast,
            generation_forecast=total_generation_forecast,
            price_forecast=price_forecast,
            horizon_hours=horizon_hours
        )

        # Step 4: Calculate available capacity after storage allocation
        print("  4/5 Calculating bidding strategy...")

        available_capacity = []
        for h in range(horizon_hours):
            gen = total_generation_forecast[h]

            if storage_schedule['status'] == 'optimal':
                storage_charge = (storage_schedule['battery_charge'][h] +
                                storage_schedule['hydro_charge'][h])
                storage_discharge = (storage_schedule['battery_discharge'][h] +
                                   storage_schedule['hydro_discharge'][h])
                net_available = gen - storage_charge + storage_discharge
            else:
                net_available = gen

            available_capacity.append(max(0, net_available))

        # Step 5: Bidding optimization
        zone_bid_data = {}
        for zone in self.zones:
            zone_capacity = available_capacity[0] / len(self.zones)  # Simplified distribution

            # Determine demand level
            demand_ratio = total_demand_forecast[0] / total_generation_forecast[0] if total_generation_forecast[0] > 0 else 1
            if demand_ratio > 1.1:
                demand_level = 'high'
            elif demand_ratio < 0.9:
                demand_level = 'low'
            else:
                demand_level = 'medium'

            zone_bid_data[zone] = {
                'available_capacity_mw': zone_capacity,
                'generation_cost': 2700,  # Weighted avg of solar and wind
                'predicted_price': price_forecast[0],
                'demand_level': demand_level
            }

        bidding_results = self.bidding_strategy.optimize_multi_zone_bidding(
            zone_bid_data,
            price_forecast
        )

        print("  5/5 Compiling results...\n")

        # Compile results
        results = {
            'timestamp': datetime.now(),
            'horizon_hours': horizon_hours,
            'forecasts': {
                'demand': total_demand_forecast,
                'generation_solar': total_solar,
                'generation_wind': total_wind,
                'generation_total': total_generation_forecast,
                'demand_by_zone': demand_forecasts,
                'generation_by_zone': generation_forecasts
            },
            'storage_schedule': storage_schedule,
            'bidding_strategy': bidding_results,
            'metrics': {
                'expected_reliability_%': (1 - np.mean(storage_schedule.get('unmet_demand', [0])) /
                                          np.mean(total_demand_forecast)) * 100
                                          if storage_schedule['status'] == 'optimal' else 0,
                'expected_loss_rate_%': storage_schedule.get('loss_rate_%', 0)
                                       if storage_schedule['status'] == 'optimal' else 0,
                'expected_ebitda_margin_%': bidding_results['overall_ebitda_margin_%']
            }
        }

        # Store in history
        self.optimization_history.append(results)

        # Print summary
        self._print_optimization_summary(results)

        return results

    def _print_optimization_summary(self, results: Dict):
        """Print optimization summary"""
        print("=" * 80)
        print("OPTIMIZATION SUMMARY")
        print("=" * 80)
        print(f"Timestamp: {results['timestamp']}")
        print(f"\nForecasts (Next Hour):")
        print(f"  Total Demand: {results['forecasts']['demand'][0]:,.0f} MW")
        print(f"  Total Generation: {results['forecasts']['generation_total'][0]:,.0f} MW")
        print(f"    - Solar: {results['forecasts']['generation_solar'][0]:,.0f} MW")
        print(f"    - Wind: {results['forecasts']['generation_wind'][0]:,.0f} MW")

        if results['storage_schedule']['status'] == 'optimal':
            print(f"\nStorage Operations:")
            print(f"  Battery Charge: {results['storage_schedule']['battery_charge'][0]:.1f} MW")
            print(f"  Battery Discharge: {results['storage_schedule']['battery_discharge'][0]:.1f} MW")
            print(f"  Hydro Charge: {results['storage_schedule']['hydro_charge'][0]:.1f} MW")
            print(f"  Hydro Discharge: {results['storage_schedule']['hydro_discharge'][0]:.1f} MW")

        print(f"\nBidding Strategy:")
        print(f"  Total Capacity Bid: {results['bidding_strategy']['total_capacity_bid_mw']:,.0f} MW")
        print(f"  Expected Revenue: Rs {results['bidding_strategy']['total_expected_revenue']:,.0f}")
        print(f"  Expected EBITDA Margin: {results['bidding_strategy']['overall_ebitda_margin_%']:.2f}%")

        print(f"\nExpected Performance:")
        print(f"  Reliability: {results['metrics']['expected_reliability_%']:.2f}% (Target: 94.3%)")
        print(f"  Loss Rate: {results['metrics']['expected_loss_rate_%']:.2f}% (Target: 8.8%)")
        print(f"  EBITDA Margin: {results['metrics']['expected_ebitda_margin_%']:.2f}% (Target: >15%)")

        # Check objectives
        objectives_met = (
            results['metrics']['expected_reliability_%'] >= 94.3 and
            results['metrics']['expected_loss_rate_%'] <= 8.8 and
            results['metrics']['expected_ebitda_margin_%'] >= 15
        )

        print(f"\n{'[OK] ALL OBJECTIVES MET' if objectives_met else '[!] REVIEW OBJECTIVES'}")
        print("=" * 80 + "\n")

    def run_simulation(self,
                      days: int = 365,
                      use_synthetic_data: bool = True) -> Dict:
        """
        Run comprehensive simulation

        Args:
            days: Number of days to simulate
            use_synthetic_data: Whether to use synthetic data (vs real data)

        Returns:
            Simulation results
        """
        print(f"\n{'=' * 80}")
        print("STARTING COMPREHENSIVE SIMULATION")
        print(f"{'=' * 80}\n")

        simulator = EnergySystemSimulator(zones=self.zones)

        if use_synthetic_data:
            print("Generating synthetic historical data (5 years)...")
            historical_data = simulator.generate_synthetic_data(days=1825)  # 5 years
        else:
            raise NotImplementedError("Real data loading not implemented. Use synthetic data.")

        # Run simulation
        results = simulator.run_simulation(
            historical_data=historical_data,
            test_period_days=days
        )

        # Generate visualizations
        print("\nGenerating visualizations...")
        sim_results = results['simulation_results']
        perf_summary = results['performance_summary']
        objectives = results['objectives_met']

        self.dashboard.plot_performance_metrics(sim_results)
        self.dashboard.create_summary_dashboard(sim_results, perf_summary)

        # Generate report
        print("Generating comprehensive report...")
        report_text = simulator.generate_report(save_path='reports/simulation_report.txt')
        print(report_text)

        html_report = self.dashboard.export_report(sim_results, perf_summary, objectives)
        print(f"\n[OK] HTML report saved to: {html_report}")
        print(f"[OK] Visualizations saved to: reports/")

        return results

    def generate_report(self):
        """Generate performance report from optimization history"""
        if not self.optimization_history:
            print("No optimization history available. Run optimization first.")
            return

        print("\nGenerating system report...")

        # Convert history to DataFrame
        metrics = []
        for run in self.optimization_history:
            metrics.append({
                'timestamp': run['timestamp'],
                'reliability_%': run['metrics']['expected_reliability_%'],
                'loss_rate_%': run['metrics']['expected_loss_rate_%'],
                'ebitda_margin_%': run['metrics']['expected_ebitda_margin_%']
            })

        df = pd.DataFrame(metrics)

        # Create visualizations
        self.dashboard.plot_performance_metrics(df)

        print(f"[OK] Report generated and saved to: {self.dashboard.output_dir}")


# Example usage
if __name__ == "__main__":
    import sys

    # Initialize system
    system = EnergyOptimizationSystem()

    # Check for quick test mode
    if len(sys.argv) > 1 and sys.argv[1] == '--quick':
        print("Running QUICK TEST simulation (7 days)...")
        simulation_results = system.run_simulation(days=7, use_synthetic_data=True)
    else:
        # Run simulation (demonstration mode with synthetic data)
        print("Running FULL simulation with synthetic data (365 days)...")
        print("TIP: Use 'python energy_optimizer.py --quick' for a 7-day test\n")
        simulation_results = system.run_simulation(days=365, use_synthetic_data=True)

    print("\n" + "=" * 80)
    print("SIMULATION COMPLETE")
    print("=" * 80)
    print("\nCheck the 'reports/' directory for detailed results and visualizations.")
