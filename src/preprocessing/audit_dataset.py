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
# PERSENTASE MISSING VALUE
# =====================================================

print("\n" + "=" * 60)
print("PERSENTASE MISSING VALUE")
print("=" * 60)

total_data = len(df)

missing = df.isnull().sum()

for column in df.columns:
    persen = (missing[column] / total_data) * 100
    print(f"{column:<20}: {missing[column]:>3} ({persen:.2f}%)")

# =====================================================
# DUPLICATE DATA
# =====================================================

duplicate_count = df.duplicated().sum()

print("\n" + "=" * 60)
print("DATA DUPLIKAT")
print("=" * 60)

print(f"Jumlah Data Duplikat : {duplicate_count}")

# =====================================================
# RINGKASAN KUALITAS DATA
# =====================================================

total_missing = df.isnull().sum().sum()

missing_percentage = (
    total_missing /
    (df.shape[0] * df.shape[1])
) * 100

duplicate_percentage = (
    duplicate_count /
    total_data
) * 100

print("\n" + "=" * 60)
print("RINGKASAN KUALITAS DATA")
print("=" * 60)

print(f"Total Data              : {total_data}")
print(f"Total Kolom             : {df.shape[1]}")
print(f"Total Missing Value     : {total_missing}")
print(f"Persentase Missing      : {missing_percentage:.2f}%")
print(f"Total Data Duplikat     : {duplicate_count}")
print(f"Persentase Duplikat     : {duplicate_percentage:.2f}%")

status = (
    "Dataset Bersih"
    if total_missing == 0 and duplicate_count == 0
    else "Perlu Preprocessing"
)

print(f"Status Dataset          : {status}")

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