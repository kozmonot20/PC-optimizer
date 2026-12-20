# ⚡ PC Optimizer — Windows RAM ve DNS Temizleme Aracı

**PC Optimizer**, Windows bilgisayarlarda biriken gereksiz bellek (RAM) yükünü hafifletmek ve internet bağlantı gecikmelerini azaltmak için DNS önbelleğini temizleyen, açık kaynaklı ve hafif bir sistem optimizasyon aracıdır.

Hem doğrudan kurup kullanmak isteyen son kullanıcılar için **hazır kurulum sihirbazı (`.exe`)**, hem de kodu inceleyip geliştirmek isteyenler için **Python kaynak kodları (`.py`)** tek pakette sunulmuştur.

---

## ✨ Öne Çıkan Özellikler

* **🧹 RAM Optimizasyonu:** Arka planda gereksiz yere tutulan bellek alanlarını temizleyerek sistem tepkiselliğini artırır.
* **🌐 DNS Önbellek Temizliği:** Windows DNS çözümleyici önbelleğini sıfırlayarak bağlantı sorunlarını ve sayfa yükleme gecikmelerini gidermeye yardımcı olur.
* **🧙‍♂️ Özel Kurulum Sihirbazı:** `kurulum_sihirbazi.exe` ile hiçbir Python kurulumuna ihtiyaç duymadan programı sisteminize kolayca kurabilirsiniz.
* **🔍 Tam Şeffaflık:** Tüm işlemlerin kaynak kodu (`optimizer.py` ve `kurulum_sihirbazi.py`) açık olarak paylaşılmıştır; arka planda ne çalıştığını satır satır görebilirsiniz.

---

## 📂 Proje Yapısı

```text
PC-optimizer/
├── kurulum_sihirbazi.exe   # Windows için hazır kurulum dosyası
├── kurulum_sihirbazi.py    # Kurulum sihirbazının Python kaynak kodu
├── optimizer.py            # Ana RAM ve DNS optimizasyon uygulaması
└── LICENSE                 # GNU GPL-3.0 Lisans dosyası
```

---

## 🚀 Kurulum ve Kullanım

### Yöntem 1: Hazır Kurulum Sihirbazı ile (Önerilen)
1. Repodaki `kurulum_sihirbazi.exe` dosyasını indirin.
2. Dosyayı çalıştırın (RAM ve DNS temizleme işlemleri sistem yetkisi gerektirdiği için **Yönetici olarak çalıştırmanız** önerilir).
3. Kurulum adımlarını takip ederek uygulamayı başlatın.

### Yöntem 2: Python Kaynak Kodundan Çalıştırma
Bilgisayarınızda Python 3 yüklüyse doğrudan kaynak kod üzerinden de çalıştırabilirsiniz:

```bash
git clone https://github.com/kozmonot20/PC-optimizer.git
cd PC-optimizer
python optimizer.py
```

---

## 🛡️ Güvenlik ve Antivirüs Notu

* Python ile derlenen `.exe` dosyaları dijital imza sertifikası taşımadığı için **Windows Defender / SmartScreen** bazen *"Bilinmeyen yayımcı"* uyarısı gösterebilir.
* Bu uyarı tamamen normaldir. Dilerseniz `.exe` dosyasını kullanmak yerine `optimizer.py` ve `kurulum_sihirbazi.py` dosyalarını inceleyip doğrudan Python ile çalıştırabilirsiniz.

---

## 📄 Lisans

Bu proje **GNU General Public License v3.0 (GPL-3.0)** ile lisanslanmıştır. Kodları inceleyebilir, geliştirebilir ve açık kaynak kalmak şartıyla paylaşabilirsiniz.
