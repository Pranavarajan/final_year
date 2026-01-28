import random
import numpy as np

class QLearningAgent:
    def __init__(self):
        self.q_table = np.zeros((5, 4))
        self.alpha = 0.5
        self.gamma = 0.9
        self.epsilon = 0.1

    def select_action(self, state):
        if random.random() < self.epsilon:
            return random.randint(0, 3)
        return int(np.argmax(self.q_table[state]))

    def update(self, state, action, reward, next_state):
        best_next = max(self.q_table[next_state])
        self.q_table[state][action] += self.alpha * (
            reward + self.gamma * best_next - self.q_table[state][action]
        )
