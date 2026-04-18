# 🔐 Python Password Manager

Bu proje, kişisel şifrelerinizi güvenli bir şekilde saklamanız için geliştirilmiş bir komut satırı uygulamasıdır.

## ✨ Özellikler
* **Master Password Sistemi:** Uygulamaya sadece sizin belirlediğiniz ana şifre ile girilebilir (SHA-256 ile hashlenmiştir).
* **Güvenli Depolama:** Kaydedilen şifreler Fernet (simetrik şifreleme) kullanılarak şifrelenir.
* **JSON Veri Tabanı:** Şifreler yapılandırılmış bir JSON dosyasında saklanır.
* **Gizlilik:** Şifreleme anahtarı ve veritabanı dosyaları `.gitignore` ile korunur, asla repoya yüklenmez.

## 🚀 Kurulum ve Çalıştırma

1. Projeyi bilgisayarınıza indirin.
2. Gerekli kütüphaneyi yükleyin:
   ```bash
   pip install cryptography