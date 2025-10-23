"""
Model Evaluator
Evaluate trained Q-learning models on CartPole environment.
"""
import gymnasium as gym
import cv2
import tensorflow as tf
from tensorflow import keras
import numpy as np


def policy(q_net, state, explore=0.0):
    """
    Select action using epsilon-greedy policy.
    
    Args:
        q_net: Trained Q-network
        state: Current state tensor
        explore: Exploration rate (epsilon)
    
    Returns:
        action: Selected action
    """
    action = tf.argmax(q_net(state)[0], output_type=tf.int32)
    if tf.random.uniform(shape=(), maxval=1) <= explore:
        action = tf.random.uniform(shape=(), minval=0, maxval=2, dtype=tf.int32)
    return action


def evaluate_model(model_path, num_episodes=5, render=True):
    """
    Evaluate a trained Q-learning model.
    
    Args:
        model_path (str): Path to saved model
        num_episodes (int): Number of evaluation episodes
        render (bool): Whether to visualize
    
    Returns:
        list: Episode rewards
    """
    env = gym.make("CartPole-v1", render_mode="rgb_array" if render else None)
    
    try:
        q_net = keras.models.load_model(model_path)
        print(f"Loaded model from {model_path}")
    except Exception as e:
        print(f"Error loading model: {e}")
        return []
    
    episode_rewards = []
    
    for episode in range(num_episodes):
        done = False
        state, info = env.reset()
        state = tf.convert_to_tensor([state])
        total_reward = 0
        step_count = 0
        
        while not done:
            if render:
                frame = env.render()
                frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
                cv2.imshow("CartPole - Evaluation", frame_bgr)
                if cv2.waitKey(100) & 0xFF == ord('q'):
                    break
            
            action = policy(q_net, state, explore=0.0)  # Greedy policy
            next_state, reward, terminated, truncated, info = env.step(action.numpy())
            done = terminated or truncated
            state = tf.convert_to_tensor([next_state])
            total_reward += reward
            step_count += 1
        
        episode_rewards.append(total_reward)
        print(f"Episode {episode + 1}: {step_count} steps | Reward: {total_reward}")
    
    env.close()
    if render:
        cv2.destroyAllWindows()
    
    print(f"\nAverage Reward: {np.mean(episode_rewards):.2f}")
    print(f"Std Dev: {np.std(episode_rewards):.2f}")
    return episode_rewards


if __name__ == "__main__":
    # Evaluate trained model
    model_path = "models/q_learning_q_net"
    evaluate_model(model_path, num_episodes=5, render=True)
