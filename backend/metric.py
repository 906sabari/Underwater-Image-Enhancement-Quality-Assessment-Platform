import cv2
import numpy as np


def block_max_min(ch, size=8):
    # max and min of every size x size block, edges that don't fit are dropped
    h, w = ch.shape
    rows, cols = h // size, w // size
    if rows == 0 or cols == 0:
        return None, None

    blocks = ch[:rows * size, :cols * size].reshape(rows, size, cols, size)
    return blocks.max(axis=(1, 3)), blocks.min(axis=(1, 3))


def calculate_ie(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    hist = cv2.calcHist([gray], [0], None, [256], [0, 256])

    p = hist / (hist.sum() + 1e-10)
    p = p[p > 0]

    return float(-np.sum(p * np.log2(p)))


def calculate_uciqe(image):
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB).astype(np.float32)

    L = lab[:, :, 0] / 255.0
    a = lab[:, :, 1] - 128.0
    b = lab[:, :, 2] - 128.0

    chroma = np.sqrt(a ** 2 + b ** 2)
    saturation = chroma / np.sqrt(chroma ** 2 + (L * 255.0) ** 2 + 1e-8)

    sigma_c = np.std(chroma)
    con_l = np.percentile(L, 99) - np.percentile(L, 1)
    mean_s = np.mean(saturation)

    return float(0.4680 * (sigma_c / 255.0) + 0.2745 * con_l + 0.2576 * mean_s)


def trimmed_stats(ch, alpha=0.1):
    values = np.sort(ch.flatten())
    trim = int(len(values) * alpha)

    if len(values) - 2 * trim > 0:
        values = values[trim:len(values) - trim]

    return values.mean(), values.std()


def calculate_uicm(image):
    img = cv2.cvtColor(image, cv2.COLOR_BGR2RGB).astype(np.float32)
    R, G, B = img[:, :, 0], img[:, :, 1], img[:, :, 2]

    rg = R - G
    yb = (R + G) / 2.0 - B

    mu_rg, sd_rg = trimmed_stats(rg)
    mu_yb, sd_yb = trimmed_stats(yb)

    uicm = -0.0268 * np.sqrt(mu_rg ** 2 + mu_yb ** 2) + 0.1586 * np.sqrt(sd_rg ** 2 + sd_yb ** 2)
    return float(uicm)


def eme(ch, size=8):
    mx, mn = block_max_min(ch, size)
    if mx is None:
        return 0.0

    # log(max/min) blows up when a block has a zero, so skip those blocks
    ok = (mx > 0) & (mn > 0)
    vals = np.zeros(mx.shape, dtype=np.float32)
    vals[ok] = np.log(mx[ok] / mn[ok])

    return float(2.0 * vals.sum() / mx.size)


def calculate_uism(image, size=8):
    img = cv2.cvtColor(image, cv2.COLOR_BGR2RGB).astype(np.float32)
    weights = [0.299, 0.587, 0.114]

    total = 0.0
    for i in range(3):
        ch = img[:, :, i]

        gx = cv2.Sobel(ch, cv2.CV_32F, 1, 0, ksize=3)
        gy = cv2.Sobel(ch, cv2.CV_32F, 0, 1, ksize=3)
        edge = np.sqrt(gx ** 2 + gy ** 2)

        total += weights[i] * eme(ch * edge, size)

    return float(total)


def calculate_uiconm(image, size=8):
    # simple version without PLIP
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY).astype(np.float32)

    mx, mn = block_max_min(gray, size)
    if mx is None:
        return 0.0

    top = mx - mn
    bottom = mx + mn
    ok = (top > 0) & (bottom > 0)

    ratio = np.zeros(mx.shape, dtype=np.float32)
    ratio[ok] = top[ok] / bottom[ok]

    terms = np.zeros_like(ratio)
    terms[ok] = ratio[ok] * np.log(ratio[ok])

    # average over all blocks, not just the non-flat ones
    return float(-terms.sum() / mx.size)


def calculate_uiqm(image):
    uicm = calculate_uicm(image)
    uism = calculate_uism(image)
    uiconm = calculate_uiconm(image)

    return float(0.0282 * uicm + 0.2953 * uism + 3.5753 * uiconm)


def calculate_metrics(image):
    return {
        "UIQM": round(calculate_uiqm(image), 6),
        "UCIQE": round(calculate_uciqe(image), 6),
        "IE": round(calculate_ie(image), 6),
    }