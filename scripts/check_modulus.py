"""Проверка открытого ключа из ролика «конец» (mPEs-TdmdQk, 0:30).

Запуск: python scripts/check_modulus.py
Нужен пакет cryptography: python -m pip install cryptography
"""
import sys
from pathlib import Path

from cryptography.hazmat.primitives.serialization import load_pem_public_key

PEM = (Path(__file__).parent / "rsa-end-public.pem").read_bytes()
SMALL_PRIME_LIMIT = 2_000_000

sys.stdout.reconfigure(encoding="utf-8")

key = load_pem_public_key(PEM).public_numbers()
n, e = key.n, key.e

print(f"Длина модуля: {n.bit_length()} бит ({len(str(n))} десятичных цифр)")
print(f"Открытая экспонента: e = {e}")

for d in (3, 7, 9, 31, 5813):
    print(f"n mod {d} = {n % d}" + ("  <- делится" if n % d == 0 else ""))

found = next((p for p in range(2, SMALL_PRIME_LIMIT) if n % p == 0), None)
print(f"Делитель меньше {SMALL_PRIME_LIMIT:,}: {found if found else 'нет'}")
