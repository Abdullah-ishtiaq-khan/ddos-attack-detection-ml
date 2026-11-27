from preprocessing.preprocessing import get_splits

X_train, X_test, y_train, y_test = get_splits()

print("Training features:", X_train.shape)
print("Testing features:", X_test.shape)

print("\nTraining labels:")
print(y_train.value_counts())

print("\nTesting labels:")
print(y_test.value_counts())

print("\nMissing values:", X_train.isna().sum().sum())