
import numpy as np

def stratified_split(X, y, test_size, seed=42):

    X = np.asarray(X)
    y = np.asarray(y)

    rng = np.random.default_rng(seed)

    train_indices = []
    test_indices = []

    for i in np.unique(y):

        # 1. Find indices belonging to this class
        class_indices = np.flatnonzero(y == i)

        # 2. Shuffle class indices
        shuffled = rng.permutation(class_indices)

        # 3. Calculate number of test samples
        n_test = round(test_size * len(shuffled))

        # 4. Preserve at least one training sample
        if len(shuffled) > 1:
            n_test = min(n_test, len(shuffled) - 1)

        # 5. Accumulate indices
        test_indices.extend(shuffled[:n_test])
        train_indices.extend(shuffled[n_test:])

    # 6. Sort indices
    train_indices = np.sort(train_indices)
    test_indices = np.sort(test_indices)

    # 7. Select X and y
    X_train = X[train_indices]
    X_test = X[test_indices]
    y_train = y[train_indices]
    y_test = y[test_indices]

    return {
        "X_train": X_train,
        "X_test": X_test,
        "y_train": y_train,
        "y_test": y_test
    }
