import os
import json
from crypto_utils import hash_password, anahtar_uret, anahtari_yukle, sifrele, sifre_coz


def main():
    dosya_master = "master_hash.txt"
    dosya_anahtar = "secret.key"
    dosya_json = "password.json"

    # --- 1. GİRİŞ VE KURULUM KONTROLÜ ---
    if os.path.exists(dosya_master):
        with open(dosya_master, "r") as f:
            kayitli_hash = f.read().strip()

        girilen_sifre = input("Master Password giriniz: ")
        if hash_password(girilen_sifre) != kayitli_hash:
            print("Hatalı şifre! Program kapatılıyor.")
            return  # Programı bitir

        print("\n[+] Giriş başarılı!")
        anahtar = anahtari_yukle()  # Şifreleme anahtarını hafızaya al

    else:
        print("--- İlk Kurulum Algılandı ---")
        sifre = input("Lütfen yeni bir Master Password belirleyiniz: ")

        # Master hash kaydı
        with open(dosya_master, "w") as f:
            f.write(hash_password(sifre))

        # Şifreleme anahtarı üretimi ve kaydı
        yeni_anahtar = anahtar_uret()
        with open(dosya_anahtar, "wb") as f:
            f.write(yeni_anahtar)

        print("Kurulum tamamlandı. Lütfen programı yeniden başlatın.")
        return

    # --- 2. ANA MENÜ DÖNGÜSÜ ---
    while True:
        print("\n--- ŞİFRE YÖNETİCİSİ ---")
        print("1- Yeni Şifre Kaydet")
        print("2- Şifreleri Listele")
        print("3- Çıkış")

        secim = input("\nSeçiminiz (1/2/3): ")

        if secim == "1":
            platform = input("Platform Adı (örn: Instagram): ")
            sifre_metni = input(f"{platform} için şifreniz: ")

            # Şifreleme işlemi
            sifreli_veri = sifrele(sifre_metni, anahtar)

            # Mevcut JSON'u oku veya boş sözlük oluştur
            veriler = {}
            if os.path.exists(dosya_json):
                with open(dosya_json, "r") as f:
                    veriler = json.load(f)

            # Yeni veriyi ekle (decode ederek string olarak saklıyoruz)
            veriler[platform] = sifreli_veri.decode()

            # JSON'u güncelle
            with open(dosya_json, "w") as f:
                json.dump(veriler, f, indent=4)
            print(f"\n[OK] {platform} şifresi güvenli bir şekilde kaydedildi.")

        elif secim == "2":
            if not os.path.exists(dosya_json):
                print("\n[!] Henüz kayıtlı bir şifre bulunamadı.")
                continue

            with open(dosya_json, "r") as f:
                veriler = json.load(f)

            print("\n--- KAYITLI ŞİFRELERİNİZ ---")
            for plat, sifre_b64 in veriler.items():
                # JSON'dan gelen string'i tekrar byte yapıp çözüyoruz
                cozulmus = sifre_coz(sifre_b64.encode(), anahtar)
                print(f"Platform: {plat:15} | Şifre: {cozulmus}")

        elif secim == "3":
            print("Güvenli çıkış yapılıyor. Görüşmek üzere!")
            break

        else:
            print("Geçersiz seçim, tekrar deneyin.")


if __name__ == "__main__":
    main()