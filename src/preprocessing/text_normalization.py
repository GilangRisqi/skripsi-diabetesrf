"""
=====================================================
Text Normalization

Version     : 1.0
Project     : Prediksi Risiko Diabetes Menggunakan
              Random Forest

Deskripsi:
Melakukan normalisasi teks pada kolom Anamnesa
menggunakan aturan berbasis regular expression (regex)
untuk menyeragamkan istilah medis sebelum dilakukan
proses ekstraksi fitur.

Output:
- Dataset hasil normalisasi
=====================================================
"""

import re
import sys
import pandas as pd


# =====================================================
# LOAD DATASET
# =====================================================

INPUT_FILE = "data/raw/data_anamnesa.xlsx"
OUTPUT_FILE = "data/processed/anamnesa_normalized.xlsx"

try:
    df = pd.read_excel(INPUT_FILE)
except FileNotFoundError:
    print("=" * 60)
    print("ERROR")
    print("=" * 60)
    print(f"File tidak ditemukan:\n{INPUT_FILE}")
    sys.exit()


# =====================================================
# VALIDASI KOLOM
# =====================================================

if "Anamnesa" not in df.columns:
    print("=" * 60)
    print("ERROR")
    print("=" * 60)
    print("Kolom 'Anamnesa' tidak ditemukan.")
    sys.exit()


# =====================================================
# NORMALIZATION RULES
# =====================================================

normalization_rules = {

    r'\b(dm t2|dmt2|dmt 2|dm|gula|penyakit gula)\b':
        'diabetes mellitus tipe 2',

    r'\briw\b':
        'riwayat',

    r'\b(ht|tensi tinggi|darah tinggi)\b':
        'hipertensi',

    r'\b(hc|chol|kolesterol|kolesterol tinggi)\b':
        'kolesterol tinggi',

    r'\bos\b':
        'pasien',

    r'\bckg\b':
        'cek kesehatan gratis',

    r'\bprb\b':
        'program rujuk balik'
}


# =====================================================
# TEXT NORMALIZATION
# =====================================================

def normalize_text(text):
    """
    Melakukan normalisasi teks berdasarkan
    aturan regex yang telah ditentukan.
    """

    if pd.isna(text):
        return text

    text = str(text).lower()

    for pattern, replacement in normalization_rules.items():
        text = re.sub(pattern, replacement, text)

    text = re.sub(r'\s+', ' ', text).strip()

    return text


# =====================================================
# APPLY NORMALIZATION
# =====================================================

df["Anamnesa"] = df["Anamnesa"].apply(normalize_text)


# =====================================================
# SAVE DATASET
# =====================================================

df.to_excel(OUTPUT_FILE, index=False)


# =====================================================
# OUTPUT
# =====================================================

print("=" * 60)
print("TEXT NORMALIZATION")
print("=" * 60)

print(f"File Input      : {INPUT_FILE}")
print("Kolom           : Anamnesa")
print(f"Jumlah Data     : {len(df)}")
print(f"Jumlah Aturan   : {len(normalization_rules)}")
print(f"File Output     : {OUTPUT_FILE}")

print("\nText Normalization Berhasil.")

print("=" * 60)