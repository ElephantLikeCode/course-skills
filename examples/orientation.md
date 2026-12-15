# Sensor readings · Synthetic lesson

## §1 · Score on a fixed axis

Each row of X is an observation. Its columns are three sensor readings in the same units. The readings are already referenced to a fixed origin. The instructor asks for one signed coordinate per observation along the given unit column direction w.

```text
X = [[1, 2, 3],
     [4, 1, 2]]
w = [2, 1, 2]^T / 3
```

## §2 · A student's draft

“I wrote down the row for the first observation and got a scalar from a dot product. For the whole class I used w^T X. My partner wrote w^T X^T. Must both methods return the same column vector? Do I need to subtract the column means first?”
