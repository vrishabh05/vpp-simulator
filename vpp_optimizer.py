"""
VPP Optimization Engine: Linear Programming
"""

import numpy as np
from scipy.optimize import linprog

class VPPOptimizer:
    """Optimize dispatch using Linear Programming"""
    
    def __init__(self, num_homes=200000):
        self.num_homes = num_homes
        self.home_capacity = 13.5  # kW
        self.min_emergency_soc = 0.30
    
    def optimize_dispatch(self, target_mw, home_socs, market_price, regulation_price, customer_satisfaction):
        """Mathematically optimal dispatch using scipy"""
        
        target_kw = target_mw * 1000
        home_capacity_kw = np.full(self.num_homes, self.home_capacity)
        
        # Max dispatch per home
        max_dispatch = np.minimum(
            home_capacity_kw,
            (home_socs - self.min_emergency_soc) * 13.5 * 1000
        )
        
        # Customer satisfaction factor
        satisfaction_factor = np.maximum(0, customer_satisfaction / 5.0)
        available_with_satisfaction = max_dispatch * satisfaction_factor
        
        # Objective: Maximize revenue
        c = -np.ones(self.num_homes) * market_price
        c += -np.ones(self.num_homes) * (regulation_price * 0.1)
        
        # Bounds
        bounds = [(0, available_with_satisfaction[i]) for i in range(self.num_homes)]
        
        # Constraint: Meet minimum target
        A_ub = -np.ones((1, self.num_homes))
        b_ub = np.array([-target_kw])
        
        # Solve
        result = linprog(
            c=c,
            A_ub=A_ub,
            b_ub=b_ub,
            bounds=bounds,
            method='highs-ipm',
            options={'presolve': True}
        )
        
        if not result.success:
            return {
                'success': False,
                'dispatch_mw': 0,
                'homes_selected': 0,
                'revenue': 0
            }
        
        dispatch_kw = result.x
        dispatch_mw = dispatch_kw.sum() / 1000
        selected_homes = np.where(dispatch_kw > 0.1)[0]
        revenue = dispatch_mw * market_price
        
        return {
            'success': True,
            'dispatch_mw': dispatch_mw,
            'dispatch_kw': dispatch_kw,
            'homes_selected': len(selected_homes),
            'revenue': revenue,
            'homes_list': selected_homes
        }
    
    def optimize_market_bid(self, available_mw, predicted_prices_24h, regulation_opportunity):
        """Day-ahead bidding strategy"""
        
        bid_strategy = []
        for hour, price in enumerate(predicted_prices_24h):
            if price > 80:
                bid_mw = available_mw * 0.9
            elif price > 50:
                bid_mw = available_mw * 0.6
            else:
                bid_mw = available_mw * 0.2
            
            bid_strategy.append({
                'hour': hour,
                'predicted_price': price,
                'bid_mw': bid_mw
            })
        
        total_bid = sum([b['bid_mw'] for b in bid_strategy])
        expected_revenue = sum([b['bid_mw'] * b['predicted_price'] for b in bid_strategy])
        
        return {
            'strategy': bid_strategy,
            'total_bid_mw': total_bid,
            'expected_revenue': expected_revenue,
            'regulation_available': available_mw - total_bid / 24
        }


if __name__ == "__main__":
    print("Testing VPP Optimizer\n")
    optimizer = VPPOptimizer(200000)
    home_socs = np.random.uniform(0.5, 0.95, 200000)
    customer_sat = np.random.uniform(3.5, 5.0, 200000)
    
    result = optimizer.optimize_dispatch(300, home_socs, 105.48, 4.50, customer_sat)
    print(f"Dispatch: {result['dispatch_mw']:.1f} MW | Homes: {result['homes_selected']:,}")
    