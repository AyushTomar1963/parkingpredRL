import gymnasium as gym
import numpy as np
cliffenv=gym.make("CliffWalking-v1",render_mode="ansi")
done=False
state, info=cliffenv.reset()
print(state)
while not done:
    print(cliffenv.render())
    action=np.random.randint(low=0,high=4)
    print(state,action)
    state_,reward,terminated,truncated,info=cliffenv.step(action)
    done=terminated or truncated
    state=state_
cliffenv.close()