import random
import math

class SimpleMLModel:
    def __init__(self):
        # Training data for AI recommendations
        self.training_data = {
            'Living Room': {'Modern': 350000, 'Minimalist': 280000, 'Industrial': 420000, 'Bohemian': 310000, 'Scandinavian': 330000},
            'Bedroom': {'Modern': 250000, 'Minimalist': 200000, 'Industrial': 300000, 'Bohemian': 220000, 'Scandinavian': 240000},
            'Kitchen': {'Modern': 450000, 'Minimalist': 380000, 'Industrial': 520000, 'Bohemian': 400000, 'Scandinavian': 430000},
            'Bathroom': {'Modern': 280000, 'Minimalist': 230000, 'Industrial': 320000, 'Bohemian': 250000, 'Scandinavian': 270000},
            'Workspace': {'Modern': 180000, 'Minimalist': 150000, 'Industrial': 220000, 'Bohemian': 160000, 'Scandinavian': 170000}
        }
        
        # Style preferences based on budget ranges
        self.budget_preferences = {
            (0, 200000): ['Minimalist', 'Bohemian'],
            (200000, 350000): ['Scandinavian', 'Modern', 'Minimalist'],
            (350000, 500000): ['Modern', 'Industrial', 'Scandinavian'],
            (500000, float('inf')): ['Industrial', 'Modern']
        }
    
    def predict_style(self, room, budget, room_size):
        # AI logic: recommend style based on budget and room
        suitable_styles = []
        for (min_budget, max_budget), styles in self.budget_preferences.items():
            if min_budget <= budget < max_budget:
                suitable_styles = styles
                break
        
        if not suitable_styles:
            suitable_styles = ['Modern', 'Minimalist']
        
        # Weight by room compatibility
        if room in self.training_data:
            room_styles = list(self.training_data[room].keys())
            suitable_styles = [s for s in suitable_styles if s in room_styles]
        
        return random.choice(suitable_styles) if suitable_styles else 'Modern'
    
    def predict_cost(self, style, room_size):
        # AI cost prediction with room size factor
        base_costs = {
            'Modern': 2500, 'Minimalist': 2000, 'Industrial': 3000,
            'Bohemian': 2200, 'Scandinavian': 2300
        }
        
        base_rate = base_costs.get(style, 2000)
        
        # Add complexity factor based on room size
        complexity_factor = 1 + (room_size - 200) / 1000
        complexity_factor = max(0.8, min(complexity_factor, 1.5))
        
        # Add some AI "learning" variation
        variation = random.uniform(0.9, 1.1)
        
        predicted_cost = room_size * base_rate * complexity_factor * variation
        return max(predicted_cost, 50000)  # Minimum cost

# Initialize ML model
ml_model = SimpleMLModel()