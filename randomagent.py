import gymnasium as gym
import tensorflow as tf
import cv2
import numpy as np
env=gym.make("CartPole-v1", render_mode="rgb_array")
for episode in range(5):
    done=False
    state, info = env.reset()
    print(f"Starting Episode {episode + 1}")
    step_count = 0
    while not done:
        frame=env.render()
        # Convert RGB to BGR for OpenCV
        frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        cv2.imshow("CartPole",frame_bgr)
        if cv2.waitKey(100) & 0xFF == ord('q'):
            break
        action=tf.random.uniform(shape=(),minval=0,maxval=2,dtype=tf.int32).numpy()
        state_,reward,terminated,truncated,info=env.step(action)
        done = terminated or truncated
        state = state_
        step_count += 1
    print(f"Episode {episode + 1} finished after {step_count} steps")
env.close()
