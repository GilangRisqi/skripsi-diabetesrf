"""
=====================================================
Audit Dataset
=====================================================

File        : audit_dataset.py
Deskripsi   :
Melakukan audit awal terhadap dataset mentah tanpa
mengubah isi dataset. Audit ini bertujuan untuk
mengetahui kondisi data sebelum dilakukan proses
preprocessing.

Output:
- Jumlah baris dan kolom
- Nama kolom
- Tipe data
- Missing value
- Data duplikat
- Statistik dasar
=====================================================
"""

import pandas as pd


# =====================================================
# LOAD DATASET
# =====================================================

FILE_PATH = "data/raw/data_anamnesa.xlsx"

try:
    df = pd.read_excel(FILE_PATH)
except FileNotFoundError:
    print(f"File tidak ditemukan:\n{FILE_PATH}")
    exit()


# =====================================================
# INFORMASI DATASET
# =====================================================

print("=" * 60)
print("AUDIT DATASET")
print("=" * 60)

print(f"Nama File      : {FILE_PATH}")
print(f"Jumlah Baris   : {df.shape[0]}")
print(f"Jumlah Kolom   : {df.shape[1]}")


# =====================================================
# NAMA KOLOM
# =====================================================

print("\n" + "=" * 60)
print("NAMA KOLOM")
print("=" * 60)

for i, column in enumerate(df.columns, start=1):
    print(f"{i}. {column}")


# =====================================================
# TIPE DATA
# =====================================================

print("\n" + "=" * 60)
print("TIPE DATA")
print("=" * 60)

print(df.dtypes)


# =====================================================
# MISSING VALUE
# =====================================================

print("\n" + "=" * 60)
print("MISSING VALUE")
print("=" * 60)

print(df.isnull().sum())


# =====================================================
# DUPLICATE DATA
# =====================================================

duplicate_count = df.duplicated().sum()

print("\n" + "=" * 60)
print("DATA DUPLIKAT")
print("=" * 60)

print(f"Jumlah Data Duplikat : {duplicate_count}")


# =====================================================
# STATISTIK DATA
# =====================================================

print("\n" + "=" * 60)
print("STATISTIK DATA")
print("=" * 60)

print(df.describe(include="all"))


# =====================================================
# SELESAI
# =====================================================

print("\n" + "=" * 60)
print("Audit Dataset Selesai")
print("=" * 60)