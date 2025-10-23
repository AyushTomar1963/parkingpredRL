"""
Random Agent for CartPole-v1
Baseline agent that takes random actions to establish performance floor.
"""
import gymnasium as gym
import tensorflow as tf
import cv2
import numpy as np


def run_random_agent(num_episodes=5, render=True):
    """
    Run a random agent on CartPole environment.
    
    Args:
        num_episodes (int): Number of episodes to run
        render (bool): Whether to visualize with OpenCV
    
    Returns:
        list: Episode rewards
    """
    env = gym.make("CartPole-v1", render_mode="rgb_array" if render else None)
    episode_rewards = []
    
    for episode in range(num_episodes):
        done = False
        state, info = env.reset()
        print(f"Starting Episode {episode + 1}")
        step_count = 0
        total_reward = 0
        
        while not done:
            if render:
                frame = env.render()
                # Convert RGB to BGR for OpenCV
                frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
                cv2.imshow("CartPole - Random Agent", frame_bgr)
                if cv2.waitKey(100) & 0xFF == ord('q'):
                    break
            
            # Random action selection
            action = tf.random.uniform(shape=(), minval=0, maxval=2, dtype=tf.int32).numpy()
            
            state, reward, terminated, truncated, info = env.step(action)
            done = terminated or truncated
            total_reward += reward
            step_count += 1
        
        episode_rewards.append(total_reward)
        print(f"Episode {episode + 1} finished after {step_count} steps | Reward: {total_reward}")
    
    env.close()
    if render:
        cv2.destroyAllWindows()
    
    print(f"\nAverage Reward: {np.mean(episode_rewards):.2f}")
    return episode_rewards


if __name__ == "__main__":
    run_random_agent(num_episodes=5, render=True)
