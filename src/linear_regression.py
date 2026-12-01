import numpy as np

def hypothesis(X, m, c):
    y_predicted = m * X + c
    return y_predicted


def compute_cost(y_actual, y_predicted):
    errors = y_predicted - y_actual
    squared_errors = errors ** 2
    cost = np.mean(squared_errors)

    return cost