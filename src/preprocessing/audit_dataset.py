"""
=====================================================
Audit Dataset

Version     : 2.2
Project     : Prediksi Risiko Diabetes Menggunakan
              Random Forest

Deskripsi:
Melakukan audit awal terhadap dataset mentah tanpa
mengubah isi dataset. Audit ini bertujuan untuk
mengetahui kondisi data sebelum dilakukan proses
preprocessing.

Output:
- Informasi dataset
- Nama kolom
- Tipe data
- Missing value
- Persentase missing value
- Detail missing value
- Data duplikat
- Detail data duplikat
- Ringkasan kualitas data
- Statistik dasar
=====================================================
"""

import sys
import pandas as pd


# =====================================================
# LOAD DATASET
# =====================================================

FILE_PATH = "data/raw/data_anamnesa.xlsx"

try:
    df = pd.read_excel(FILE_PATH)
except FileNotFoundError:
    print(f"File tidak ditemukan:\n{FILE_PATH}")
    sys.exit()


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

missing = df.isnull().sum()
print(missing)


# =====================================================
# PERSENTASE MISSING VALUE
# =====================================================

print("\n" + "=" * 60)
print("PERSENTASE MISSING VALUE")
print("=" * 60)

total_data = len(df)

for column in df.columns:
    percentage = (missing[column] / total_data) * 100
    print(f"{column:<20}: {missing[column]:>3} ({percentage:.2f}%)")


# =====================================================
# DETAIL MISSING VALUE
# =====================================================

print("\n" + "=" * 60)
print("DETAIL MISSING VALUE")
print("=" * 60)

missing_rows = df[df.isnull().any(axis=1)]

if missing_rows.empty:
    print("Tidak ditemukan missing value.")
else:
    for index, row in missing_rows.iterrows():

        missing_columns = row[row.isnull()].index.tolist()

        excel_row = index + 2

        print(f"\nBaris Excel {excel_row}")

        for column in missing_columns:
            print(f" - {column}")


# =====================================================
# DATA DUPLIKAT
# =====================================================

duplicate_count = df.duplicated().sum()

print("\n" + "=" * 60)
print("DATA DUPLIKAT")
print("=" * 60)

print(f"Jumlah Data Duplikat : {duplicate_count}")


# =====================================================
# DETAIL DATA DUPLIKAT
# =====================================================

print("\n" + "=" * 60)
print("DETAIL DATA DUPLIKAT")
print("=" * 60)

duplicate_rows = df[df.duplicated()]

if duplicate_rows.empty:
    print("Tidak ditemukan data duplikat.")
else:
    for index in duplicate_rows.index:

        excel_row = index + 2

        print(f"Baris Excel {excel_row}")


# =====================================================
# RINGKASAN KUALITAS DATA
# =====================================================

total_missing = missing.sum()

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