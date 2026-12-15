import cv2
import numpy as np


def to_uint8(img):
    img = np.nan_to_num(img)
    return np.clip(img, 0, 255).astype(np.uint8)


def gray_world(image):
    img = image.astype(np.float32)
    means = img.mean(axis=(0, 1))
    gains = means.mean() / (means + 1e-8)
    return to_uint8(img * gains)


def red_channel_compensation(image, alpha=1.0):
    img = image.astype(np.float32)
    b, g, r = cv2.split(img)

    # red is the first one to die underwater, so push it towards green
    r = r + alpha * (g.mean() - r.mean())

    return to_uint8(cv2.merge([b, g, r]))


def adaptive_color_compensation(image, alpha=0.8, beta=0.5):
    img = image.astype(np.float32)
    means = img.mean(axis=(0, 1))
    gains = means.mean() / (means + 1e-8)

    # don't apply the full gain, soften it
    gains = 1.0 + alpha * (gains - 1.0)
    compensated = img * gains

    # mix back some of the original
    out = beta * compensated + (1 - beta) * img
    return to_uint8(out)


def retinex(img, sigmas):
    out = np.zeros_like(img)
    for s in sigmas:
        blur = cv2.GaussianBlur(img, (0, 0), s)
        out += np.log10(img) - np.log10(blur + 1e-8)
    return out / len(sigmas)


def stretch(result):
    # percentile stretch per channel
    for c in range(3):
        ch = result[:, :, c]
        lo, hi = np.percentile(ch, (1, 99))
        if hi > lo:
            result[:, :, c] = (ch - lo) / (hi - lo) * 255
        else:
            result[:, :, c] = 0
    return result


def msr(image, sigmas=(15, 80, 250)):
    img = image.astype(np.float32) + 1.0
    return to_uint8(stretch(retinex(img, sigmas)))


def msrcr(image, sigmas=(15, 80, 250), alpha=125, beta=46, gain=192, offset=-30):
    img = image.astype(np.float32) + 1.0
    r = retinex(img, sigmas)

    total = img.sum(axis=2, keepdims=True)
    color = beta * (np.log10(alpha * img) - np.log10(total + 1e-8))

    result = gain * (r * color + offset / 255.0)
    return to_uint8(stretch(result))


def clahe_enhancement(image, clip_limit=2.0, grid=(8, 8)):
    l, a, b = cv2.split(cv2.cvtColor(image, cv2.COLOR_BGR2LAB))
    clahe = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=grid)
    lab = cv2.merge([clahe.apply(l), a, b])
    return cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)


def process_all_algorithms(image):
    return {
        "Gray World": gray_world(image),
        "Red Channel Compensation": red_channel_compensation(image),
        "Adaptive Color Compensation": adaptive_color_compensation(image),
        "MSRCR": msrcr(image),
        "CLAHE": clahe_enhancement(image),
        "MSR": msr(image),
    }