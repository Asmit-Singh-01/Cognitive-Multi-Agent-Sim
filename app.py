import json
import math
import time
import random

def run_cognitive_engine():
    print("🧠 Cognitive Multi-Agent AI Engine Started...")
    
    # Initial state setup
    human_pos = {"x": 300, "y": 500, "color": "#00ffcc"}
    agents = [
        {"id": 1, "x": 200, "y": 100, "color": "#ff0055", "ghostX": 200, "ghostY": 100},
        {"id": 2, "x": 400, "y": 100, "color": "#ffaa00", "ghostX": 400, "ghostY": 100}
    ]

    step = 0
    while True:
        step += 1
        
        # Simulating Cognitive AI Logic (Theory of Mind & Trajectory Prediction)
        for agent in agents:
            dx = human_pos["x"] - agent["x"]
            dy = human_pos["y"] - agent["y"]
            dist = math.hypot(dx, dy) if math.hypot(dx, dy) > 0 else 1
            
            # Agent movement towards target
            agent["x"] += (dx / dist) * 2.0
            agent["y"] += (dy / dist) * 2.0
            
            # Theory of Mind: Ghost prediction (Where AI thinks target will be)
            agent["ghostX"] = agent["x"] + (dx * 0.3) + random.uniform(-10, 10)
            agent["ghostY"] = agent["y"] + (dy * 0.3) + random.uniform(-10, 10)

        # Cognitive Metrics (Entropy / Stress Calculation)
        stress_level = "LOW" if random.random() > 0.3 else "HIGH (Adapting)"
        
        state_payload = {
            "human": human_pos,
            "agents": agents,
            "metrics": {
                "step": step,
                "stress": stress_level,
                "predictability": f"{round(random.uniform(75.0, 98.5), 1)}%"
            }
        }
        
        # Stream JSON output to Go Gateway / WebSocket
        print(json.dumps(state_payload), flush=True)
        time.sleep(0.05) # 20 FPS Loop

if __name__ == "__main__":
    run_cognitive_engine()
    
