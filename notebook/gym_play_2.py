# %%
import gymnasium as gym
import numpy as np
from IPython.display import Image as IPImage
from IPython.display import display
from PIL import Image

# %%
# 環境を初期化（rgb_arrayモードで画像として取得）
# terminated（エピソード終了）
# truncated（打ち切り）
env = gym.make("CartPole-v1", render_mode="rgb_array")
observation, info = env.reset()

frames = []
for _ in range(200):
    action = env.action_space.sample()
    observation, reward, terminated, truncated, info = env.step(action)

    # フレームを保存
    frames.append(Image.fromarray(env.render()))

    if terminated or truncated:
        observation, info = env.reset()

env.close()

# GIFとして保存・表示
gif_path = "cartpole.gif"
frames[0].save(gif_path, save_all=True, append_images=frames[1:], duration=50, loop=0)
display(IPImage(filename=gif_path))
# %%
print("Observation space:", env.observation_space)
print("Observation space shape:", env.observation_space.shape)
print("Observation:", observation)
print("Action space:", env.action_space)

# %%
