import numpy as np

def number_plots(rows, cols):
    total = rows * cols
    nums = np.arange(1, total + 1)
    return nums.reshape(rows, cols)

def corner_block(grid, k):
    return grid[-k:, -k:]

def to_weeks(daily):
    weeks = len(daily) // 7
    full = daily[:weeks * 7]
    return full.reshape(-1, 7)

def repair(readings):
    result = readings.astype(float)
    mask = result < 0
    avg = result[~mask].mean()
    result[mask] = avg
    return result

def dry_fields(moisture, limit=30):
    avg = moisture.mean(axis=1)
    return np.where(avg < limit)[0]

def irrigation_days(moisture, limit=30):
    dry = moisture < limit
    return dry.sum(axis=1)

def broadcast_shape(a, b):
    n = max(len(a), len(b))
    a = (1,) * (n - len(a)) + a
    b = (1,) * (n - len(b)) + b
    result = []
    for i in range(n):
        if a[i] == b[i] or b[i] == 1:
            result.append(a[i])
        elif a[i] == 1:
            result.append(b[i])
        else:
            return None
    return tuple(result)

def calibrate(readings, error):
    error = error.reshape(-1, 1)
    return readings - error

def standardise(X):
    mean = X.mean(axis=0)
    std = X.std(axis=0)
    std[std == 0] = 1
    return (X - mean) / std

def to_gray(img):
    weights = np.array([0.299, 0.587, 0.114])
    gray = (img * weights).sum(axis=2)
    return np.round(gray).astype(np.uint8)

def brighten(img, amount):
    new_img = img.astype(int) + amount
    new_img = np.clip(new_img, 0, 255)
    return new_img.astype(np.uint8)

def centre_mirror(img, size):
    top = (img.shape[0] - size) // 2
    left = (img.shape[1] - size) // 2
    crop = img[top:top + size, left:left + size]
    return crop[:, ::-1]

def fast_distances(plants, pump):
    diff = plants - pump
    total = (diff ** 2).sum(axis=1)
    return np.sqrt(total)

def brighten_left_half(img, amount):
    out = img.copy()
    middle = img.shape[1] // 2
    left = out[:, :middle].astype(int) + amount
    out[:, :middle] = np.clip(left, 0, 255)
    return out
