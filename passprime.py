import numpy as np
import hashlib
import os

def primes_upto(n):
    sieve = np.ones(n+1, dtype=bool)
    sieve[0:2] = False
    for i in range(2, int(n**0.5)+1):
        if sieve[i]:
            sieve[i*i:n+1:i] = False
    return np.nonzero(sieve)[0]

def custom_prime_hash(text):
    data = np.array([ord(c) for c in text])
    prime_indices = primes_upto(len(text)-1)
    projected = data[prime_indices]
    return str(sum(projected) % 97)  # string döndür

def secure_hash(password, salt=None):
    if salt is None:
        salt = os.urandom(16).hex()  # rastgele salt üret
    
    # 1. Senin asal-indeks hash fonksiyonunu uygula
    prime_part = custom_prime_hash(password + salt)
    
    # 2. SHA-256 ile güvenli özet üret
    sha = hashlib.sha256()
    sha.update((password + salt + prime_part).encode("utf-8"))
    final_hash = sha.hexdigest()
    
    return final_hash, salt

# Kullanıcı kayıt olurken
password = "MySecret123"
stored_hash, salt = secure_hash(password)

print("Veritabanına kaydedilecek:")
print("Salt:", salt)
print("Hash:", stored_hash)

# Kullanıcı giriş yaparken
entered_password = "MySecret123"
check_hash, _ = secure_hash(entered_password, salt)

if check_hash == stored_hash:
    print("Login başarılı ✅")
else:
    print("Yanlış parola ❌")
