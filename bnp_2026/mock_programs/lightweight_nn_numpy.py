"""Minimal MLP in NumPy with one hidden layer and backprop.
Good for interviews to show understanding of training loops and gradients.
"""
import numpy as np


def sigmoid(x):
    return 1 / (1 + np.exp(-x))


def sigmoid_grad(x):
    s = sigmoid(x)
    return s * (1 - s)


class SimpleMLP:
    def __init__(self, in_dim, hid_dim, out_dim):
        self.W1 = np.random.randn(in_dim, hid_dim) * 0.1
        self.b1 = np.zeros(hid_dim)
        self.W2 = np.random.randn(hid_dim, out_dim) * 0.1
        self.b2 = np.zeros(out_dim)

    def forward(self, x):
        self.z1 = x.dot(self.W1) + self.b1
        self.h1 = sigmoid(self.z1)
        self.z2 = self.h1.dot(self.W2) + self.b2
        self.out = sigmoid(self.z2)
        return self.out

    def backward(self, x, y, lr=1e-1):
        m = x.shape[0]
        dz2 = (self.out - y) * sigmoid_grad(self.z2)
        dW2 = self.h1.T.dot(dz2) / m
        db2 = dz2.mean(axis=0)

        dh1 = dz2.dot(self.W2.T)
        dz1 = dh1 * sigmoid_grad(self.z1)
        dW1 = x.T.dot(dz1) / m
        db1 = dz1.mean(axis=0)

        self.W2 -= lr * dW2
        self.b2 -= lr * db2
        self.W1 -= lr * dW1
        self.b1 -= lr * db1


def accuracy(preds, labels):
    preds = (preds > 0.5).astype(int)
    return (preds.flatten() == labels.flatten()).mean()


if __name__ == '__main__':
    # Synthetic binary classification
    np.random.seed(0)
    N = 1000
    D = 10
    X = np.random.randn(N, D)
    true_w = np.random.randn(D, 1)
    probs = sigmoid(X.dot(true_w))
    y = (probs > 0.5).astype(int)

    model = SimpleMLP(in_dim=D, hid_dim=16, out_dim=1)
    for epoch in range(200):
        out = model.forward(X)
        model.backward(X, y, lr=0.5)
        if epoch % 20 == 0:
            print(f'Epoch {epoch} acc={accuracy(out, y):.4f}')

    print('Final:', accuracy(model.forward(X), y))
