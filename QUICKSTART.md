# Quick Start Guide

## Initial Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Verify Installation
```bash
python -c "import gymnasium; import tensorflow; print('All dependencies installed!')"
```

### 3. Check GPU (Optional)
```bash
python -c "import tensorflow as tf; print('GPUs:', tf.config.list_physical_devices('GPU'))"
```

## Running Examples

### Random Agent (Baseline)
```bash
python agents/random_agent.py
```
Expected output: ~20-40 steps per episode

### CliffWalking Environment
```bash
python agents/cliffwalking_agent.py
```
Watch the agent navigate the grid world

### Evaluate Trained Model
```bash
python utils/evaluator.py
```
Note: Requires a trained model in `models/` directory

## Training Your Own Agent

### SARSA Example
```python
from agents.sarsa_agent import train_sarsa

# Train SARSA on CliffWalking
q_table = train_sarsa(episodes=500, alpha=0.1, epsilon=0.1)
```

### DQN Example
```python
from agents.dqn_agent import train_dqn

# Train DQN on CartPole
model = train_dqn(episodes=1000, batch_size=32)
model.save('models/my_dqn_model')
```

## Troubleshooting

### NumPy Version Error
```bash
pip install "numpy<2.0"
```

### Pygame Not Found
```bash
pip install "gymnasium[classic-control]"
```

### OpenCV Window Not Showing
- Check if window is behind other windows
- Ensure `render_mode="rgb_array"` is set
- Verify BGR conversion for OpenCV

### TensorFlow GPU Not Detected
```bash
# Install CUDA-enabled TensorFlow
pip install tensorflow[and-cuda]

# Check NVIDIA driver
nvidia-smi
```

## Next Steps

1. Modify hyperparameters in agent files
2. Try different environments from Gymnasium
3. Implement your own RL algorithm
4. Compare performance across algorithms

## Resources

- [Gymnasium Docs](https://gymnasium.farama.org/)
- [TensorFlow Tutorials](https://www.tensorflow.org/tutorials)
- [RL Book (Sutton & Barto)](http://incompleteideas.net/book/)
