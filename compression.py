
import cv2
import numpy as np
import pywt
import os


# 1. Load Image
def load_image(image_path):

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Image not found!")

    # Convert BGR to Grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    return gray


# 2. Calculate PSNR
def calculate_psnr(original, reconstructed):

    mse = np.mean(
        (original.astype(float) -
         reconstructed.astype(float)) ** 2
    )

    if mse == 0:
        return float('inf')

    psnr = 10 * np.log10((255 ** 2) / mse)

    return psnr


# 3. Wavelet Compression
def compress_image(image, threshold=20):

    # Apply Haar Wavelet Transform
    coeffs = pywt.dwt2(image, 'haar')

    LL, (LH, HL, HH) = coeffs

    # Apply Thresholding
    LH = pywt.threshold(LH, threshold, mode='soft')
    HL = pywt.threshold(HL, threshold, mode='soft')
    HH = pywt.threshold(HH, threshold, mode='soft')

    # Inverse Wavelet Transform
    reconstructed = pywt.idwt2(
        (LL, (LH, HL, HH)), 'haar'
    )

    # Match original dimensions
    reconstructed = reconstructed[
        :image.shape[0],
        :image.shape[1]
    ]

    # Convert to valid pixel values
    reconstructed = np.clip(
        reconstructed, 0, 255
    ).astype(np.uint8)

    # Calculate PSNR
    psnr = calculate_psnr(image, reconstructed)

    # Count retained coefficients
    arrays = [LL, LH, HL, HH]

    total = sum(arr.size for arr in arrays)

    retained = sum(
        np.count_nonzero(arr) for arr in arrays
    )

    # Coefficient sparsity ratio
    ratio = total / retained if retained else float('inf')

    return reconstructed, psnr, ratio


# 4. Save Compressed Image
def save_image(image, filename):

    os.makedirs("output", exist_ok=True)

    path = os.path.join("output", filename)

    cv2.imwrite(path, image)

    return path
