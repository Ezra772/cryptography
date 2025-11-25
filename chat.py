
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def mod_inverse(e, phi):
    t, newt = 0, 1
    r, newr = phi, e

    while newr != 0:
        q = r // newr
        t, newt = newt, t - q * newt
        r, newr = newr, r - q * newr

    if r > 1:
        return None  

    if t < 0:
        t = t + phi

    return t


# GENERATE e, d, n, phi
def rsa_keygen(p, q):
    n = p * q
    phi = (p - 1) * (q - 1)

    e = 3
    while gcd(e, phi) != 1:
        e += 2

    d = mod_inverse(e, phi)
    return e, d, n, phi


# ENKRIPSI
def rsa_encrypt(message, e, n):
    return [pow(ord(char), e, n) for char in message]


# DEKRIPSI
def rsa_decrypt(cipher, d, n):
    return ''.join(chr(pow(c, d, n)) for c in cipher)


print("=== RSA ENCRYPTION / DECRYPTION ===")
print("Masukkan dua angka prima p dan q (minimal 5 untuk hasil terbaik).")

p = int(input("Masukkan p: "))
q = int(input("Masukkan q: "))

e, d, n, phi = rsa_keygen(p, q)

print("\n=== RSA Keys ===")
print(f"n = {n}")
print(f"phi = {phi}")
print(f"e (public key) = {e}")
print(f"d (private key) = {d}")



while True:
    print("\n=== Menu ===")
    print("1. Enkripsi Pesan")
    print("2. Dekripsi Pesan")
    print("3. Keluar")

    choice = input("Pilih opsi (1/2/3): ")

    if choice == "1":
        text = input("\nMasukkan pesan untuk dienkripsi: ")
        cipher = rsa_encrypt(text, e, n)
        print("Cipher:", cipher)

    elif choice == "2":
        cipher_input = input("\nMasukkan cipher (pisahkan dengan koma): ")
        cipher_list = [int(x) for x in cipher_input.split(",")]
        plain = rsa_decrypt(cipher_list, d, n)
        print("Hasil dekripsi:", plain)

    elif choice == "3":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid, coba lagi.")
