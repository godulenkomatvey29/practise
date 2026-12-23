"""Проверка четырёх задач из bonus_students.md."""
import numpy as np
import pandas as pd

before = np.array([0, 0, 10])
after = np.array([0, 10, 10])
assert np.count_nonzero(before != after) == 1
assert abs(np.median(after) - np.median(before)) > abs(after.mean() - before.mean())
print('1.2: замена одного значения изменила медиану сильнее среднего')

matrix = np.zeros((30, 3), dtype=int)
values = np.arange(30)
assert matrix[:, 1].shape == (30,) and matrix[:, 1:2].shape == (30, 1)
matrix[:, 1] = values
try:
    matrix[:, 1:2] = values
except ValueError:
    pass
else:
    raise AssertionError('Присваивание несовместимых форм должно вызывать ошибку')
matrix[:, 1:2] = values[:, None]
assert np.array_equal(matrix[:, 1], values)
print('4.2: формы и все три присваивания проверены')

orders = pd.DataFrame({'key': [1, 1, 2], 'revenue': [100, 200, 500]})
details = pd.DataFrame({'key': [1, 1, 3], 'label': ['A', 'B', 'C']})
joined = orders.merge(details, on='key', how='inner')
assert len(joined) == 4 and orders.revenue.sum() == 800 and joined.revenue.sum() == 600
print('6.2: строк 3 → 4, сумма 800 → 600')

q = np.array([1., 0.])
short, long = np.array([1., 0.]), np.array([2., 2.])
cos = lambda a, b: np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
assert np.dot(q, long) > np.dot(q, short)
assert cos(q, short) > cos(q, long)
print('14.2: dot и cosine дают разные первые места')
print('Все проверки прошли')
