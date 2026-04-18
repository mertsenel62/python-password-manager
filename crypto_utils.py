import hashlib
from cryptography.fernet import Fernet

def hash_password(sifre):
    hash_objesi = hashlib.sha256(sifre.encode())
    hash_sonucu = hash_objesi.hexdigest()
    return hash_sonucu

def anahtar_uret():
    return Fernet.generate_key()

def anahtari_yukle():
    return open("secret.key", "rb").read()

def sifrele(metin, anahtar):
    f = Fernet(anahtar)
    byte_metin = metin.encode()  # Metni byte'a çeviriyoruz
    sifreli_veri = f.encrypt(byte_metin)
    return sifreli_veri

def sifre_coz(sifreli_metin, anahtar):
    f = Fernet(anahtar)
    cozulmus_byte = f.decrypt(sifreli_metin)
    return cozulmus_byte.decode()  # Byte'ı tekrar metne çeviriyoruz