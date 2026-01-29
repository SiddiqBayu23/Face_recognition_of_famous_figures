from PIL import Image
import numpy as np
import os

path = "dataset/train/Abdullah_Gul/Abdullah_Gul_0001.jpg"

# 1. Apakah file ada?
print("File exists:", os.path.exists(path))
print("File size (bytes):", os.path.getsize(path))

# 2. Coba buka dengan PIL
try:
    with Image.open(path) as img:
        print("PIL format:", img.format)
        print("PIL mode:", img.mode)
        print("PIL size:", img.size)
        # Simpan ulang untuk normalisasi
        img = img.convert('RGB')
        img.save("debug_normalized.jpg")
        print("✅ Berhasil membuka dan mengonversi dengan PIL")
except Exception as e:
    print("❌ Gagal membuka dengan PIL:", e)
    exit()

# 3. Konversi ke array dan cek properti
arr = np.array(img.convert('RGB'))
print("\nArray dtype:", arr.dtype)
print("Array shape:", arr.shape)
print("Is contiguous:", arr.flags['C_CONTIGUOUS'])
print("Min pixel:", arr.min(), "Max pixel:", arr.max())

# 4. Paksa ke kondisi ideal
arr = np.array(img.convert('RGB'), dtype=np.uint8)
arr = np.ascontiguousarray(arr)
print("\nAfter fix:")
print("dtype:", arr.dtype)
print("shape:", arr.shape)
print("contiguous:", arr.flags['C_CONTIGUOUS'])

# 5. Simpan array sebagai gambar untuk verifikasi
from PIL import Image as PImage
PImage.fromarray(arr).save("debug_array_to_image.jpg")
print("✅ Array berhasil dikonversi kembali ke gambar")
