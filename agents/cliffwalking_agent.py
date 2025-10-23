"""
CliffWalking Agent
Random exploration in the CliffWalking-v1 environment.
"""
import gymnasium as gym
import numpy as np


def run_cliffwalking(num_episodes=1, render=True):
    """
    Run agent on CliffWalking environment.
    
    Args:
        num_episodes (int): Number of episodes to run
        render (bool): Whether to render the environment
    
    Returns:
        list: Episode rewards
    """
    env = gym.make("CliffWalking-v1", render_mode="ansi" if render else None)
    episode_rewards = []
    
    for episode in range(num_episodes):
        done = False
        state, info = env.reset()
        print(f"\nStarting Episode {episode + 1}")
        print(f"Initial State: {state}")
        total_reward = 0
        step_count = 0
        
        while not done:
            if render:
                print(env.render())
            
            # Random action: 0=Up, 1=Right, 2=Down, 3=Left
            action = np.random.randint(low=0, high=4)
            print(f"State: {state}, Action: {action}")
            
            state, reward, terminated, truncated, info = env.step(action)
            done = terminated or truncated
            total_reward += reward
            step_count += 1
        
        episode_rewards.append(total_reward)
        print(f"Episode {episode + 1} finished after {step_count} steps | Total Reward: {total_reward}")
    
    env.close()
    return episode_rewards


if __name__ == "__main__":
    run_cliffwalking(num_episodes=1, render=True)
