# %%
import gymnasium as gym
import numpy as np
from PIL import Image
from IPython.display import display, Image as IPImage

# %%
env = gym.make("CartPole-v1", render_mode="rgb_array")
observation, info = env.reset()

frames = []
done = False

while not done:
    action = np.random.choice([0, 1])
    observation, reward, terminated, truncated, info = env.step(action)
    frames.append(Image.fromarray(env.render()))
    done = terminated or truncated

env.close()

# GIFとして保存・表示
gif_path = "cartpole.gif"
frames[0].save(gif_path, save_all=True, append_images=frames[1:], duration=50, loop=0)
display(IPImage(filename=gif_path))
# %%
