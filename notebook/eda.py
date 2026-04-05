# %%
import matplotlib.pyplot as plt
import numpy as np

samples = 1000
action_size = 4
Qs = []

for _ in range(samples):
    Q = np.random.randn(action_size)
    Qs.append(Q.max())
plt.hist(Qs, bins=16)
plt.axvline(x=0, color="red")
plt.axvline(x=np.array(Qs).mean(), color="cyan")
plt.show()

# %%
import matplotlib.pyplot as plt
import numpy as np

samples = 1000
action_size = 4
Qs = []

for _ in range(samples):
    Q = np.random.randn(action_size)
    Q_prime = np.random.randn(action_size)
    idx = np.argmax(Q)
    Qs.append(Q_prime[idx])
plt.hist(Qs, bins=16)
plt.axvline(x=0, color="red")
plt.axvline(x=np.array(Qs).mean(), color="cyan")
plt.show()

# %%
