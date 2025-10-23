# Reinforcement Learning Experiments

A collection of reinforcement learning algorithms implemented in Python using Gymnasium and TensorFlow.

## 🎯 Overview

This repository contains implementations of various RL algorithms applied to classic control environments:
- **Random Agent**: Baseline random policy
- **CliffWalking**: Navigation in grid world
- **SARSA**: On-policy temporal difference learning
- **Q-Learning**: Off-policy value-based learning
- **Deep Q-Network (DQN)**: Neural network-based Q-learning

## 🚀 Features

- ✅ Gymnasium environments (CartPole, CliffWalking)
- ✅ Tabular RL methods (SARSA, Q-Learning)
- ✅ Deep RL with TensorFlow/Keras
- ✅ Visualization with OpenCV
- ✅ GPU support (CUDA-enabled)

## 📋 Requirements

- Python 3.10+
- NVIDIA GPU (optional, for deep learning acceleration)

## 🛠️ Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/RL-experiments.git
cd RL-experiments
```

2. **Create virtual environment**
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

## 📦 Project Structure

```
RL-experiments/
├── agents/
│   ├── random_agent.py       # Random baseline agent
│   ├── cliffwalking_agent.py # CliffWalking environment
│   ├── sarsa_agent.py        # SARSA implementation
│   └── dqn_agent.py          # Deep Q-Network
├── models/
│   └── q_learning_q_net/     # Saved DQN models
├── utils/
│   └── evaluator.py          # Model evaluation utilities
├── requirements.txt          # Python dependencies
├── .gitignore               # Git ignore rules
└── README.md                # This file
```

## 🎮 Usage

### Random Agent (CartPole)
```bash
python agents/random_agent.py
```

### CliffWalking
```bash
python agents/cliffwalking_agent.py
```

### SARSA Training
```bash
python agents/sarsa_agent.py
```

### Evaluate Trained Model
```bash
python utils/evaluator.py
```

## 📊 Environments

### CartPole-v1
- **Objective**: Balance a pole on a moving cart
- **Actions**: Move left (0) or right (1)
- **State**: Cart position, velocity, pole angle, angular velocity
- **Reward**: +1 for each timestep pole stays upright

### CliffWalking-v1
- **Objective**: Navigate from start to goal avoiding cliff
- **Actions**: Up, Down, Left, Right
- **State**: Grid position (48 states)
- **Reward**: -1 per step, -100 for falling off cliff

## 🧠 Algorithms

### SARSA (State-Action-Reward-State-Action)
- **Type**: On-policy TD learning
- **Update**: Q(s,a) ← Q(s,a) + α[r + γQ(s',a') - Q(s,a)]
- **Exploration**: ε-greedy policy

### Q-Learning
- **Type**: Off-policy TD learning
- **Update**: Q(s,a) ← Q(s,a) + α[r + γ max Q(s',a') - Q(s,a)]
- **Exploration**: ε-greedy policy

### Deep Q-Network (DQN)
- **Type**: Value-based deep RL
- **Network**: Neural network approximates Q-function
- **Features**: Experience replay, target network

## 🎯 Results

| Algorithm | Environment | Avg Reward | Episodes |
|-----------|-------------|------------|----------|
| Random    | CartPole-v1 | ~22        | 5        |
| SARSA     | CliffWalking| TBD        | 500      |
| DQN       | CartPole-v1 | TBD        | 1000     |

## 🔧 Configuration

### GPU Support (NVIDIA RTX 4080)
```bash
# Install TensorFlow with GPU support
pip install tensorflow[and-cuda]

# Verify GPU detection
python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"
```

## 📝 Notes

- TensorFlow warnings about oneDNN and CPU instructions are informational only
- NumPy version locked to <2.0 for Gymnasium compatibility
- OpenCV used for visualization (RGB→BGR conversion required)

## 🤝 Contributing

Feel free to open issues or submit pull requests for improvements!

## 📄 License

MIT License - feel free to use this code for learning and experimentation.

## 🙏 Acknowledgments

- [Gymnasium](https://gymnasium.farama.org/) - RL environments
- [TensorFlow](https://www.tensorflow.org/) - Deep learning framework
- [OpenAI Gym](https://github.com/openai/gym) - Original gym library

## 📚 Resources

- [Sutton & Barto - Reinforcement Learning](http://incompleteideas.net/book/the-book-2nd.html)
- [Gymnasium Documentation](https://gymnasium.farama.org/)
- [Deep RL Course](https://huggingface.co/learn/deep-rl-course)

---
**Author**: Ayush  
**Hardware**: NVIDIA RTX 4080  
**Last Updated**: October 2025
