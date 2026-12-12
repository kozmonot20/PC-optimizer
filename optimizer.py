import os
import shutil
import subprocess
import tempfile
import threading
import customtkinter as ctk
import psutil

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class SystemOptimizerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("TurboClean Pro v1.0")
        self.geometry("500x420")
        self.resizable(False, False)

        # Başlık
        self.label_title = ctk.CTkLabel(self, text="TurboClean Pro", font=("Segoe UI", 24, "bold"))
        self.label_title.pack(pady=(20, 5))

        self.label_sub = ctk.CTkLabel(self, text="Sistem Optimizasyon ve Temizlik Aracı", font=("Segoe UI", 12), text_color="gray")
        self.label_sub.pack(pady=(0, 20))

        # Sistem Bilgi Kartı
        self.info_frame = ctk.CTkFrame(self)
        self.info_frame.pack(padx=30, pady=10, fill="x")

        self.cpu_label = ctk.CTkLabel(self.info_frame, text="CPU Kullanımı: Hesaplanıyor...", font=("Segoe UI", 13))
        self.cpu_label.pack(pady=(10, 5))

        self.ram_label = ctk.CTkLabel(self.info_frame, text="RAM Kullanımı: Hesaplanıyor...", font=("Segoe UI", 13))
        self.ram_label.pack(pady=(5, 10))

        # İşlem Butonları
        self.btn_clean = ctk.CTkButton(self, text="🧹 Gereksiz Dosyaları (Temp) Temizle", height=40, font=("Segoe UI", 14, "bold"), command=self.start_clean)
        self.btn_clean.pack(padx=30, pady=10, fill="x")

        self.btn_dns = ctk.CTkButton(self, text="🌐 İnternet Önbelleğini (DNS) Sıfırla", height=40, font=("Segoe UI", 14, "bold"), fg_color="#2b7a78", hover_color="#17252a", command=self.flush_dns)
        self.btn_dns.pack(padx=30, pady=10, fill="x")

        # Durum Çubuğu
        self.status_label = ctk.CTkLabel(self, text="Hazır.", font=("Segoe UI", 12), text_color="#4ecca3")
        self.status_label.pack(pady=15)

        self.update_stats()

    def update_stats(self):
        cpu = psutil.cpu_percent()
        ram = psutil.virtual_memory().percent
        self.cpu_label.configure(text=f"⚡ CPU Kullanımı: %{cpu}")
        self.ram_label.configure(text=f"🧠 RAM Kullanımı: %{ram}")
        self.after(2000, self.update_stats)

    def start_clean(self):
        self.btn_clean.configure(state="disabled")
        self.status_label.configure(text="Temizleniyor, lütfen bekleyin...", text_color="yellow")
        threading.Thread(target=self.clean_temp, daemon=True).start()

    def clean_temp(self):
        temp_dir = tempfile.gettempdir()
        deleted_count = 0
        for item in os.listdir(temp_dir):
            item_path = os.path.join(temp_dir, item)
            try:
                if os.path.isfile(item_path) or os.path.islink(item_path):
                    os.unlink(item_path)
                    deleted_count += 1
                elif os.path.isdir(item_path):
                    shutil.rmtree(item_path)
                    deleted_count += 1
            except Exception:
                pass
        self.status_label.configure(text=f"✅ Temizlik bitti! {deleted_count} gereksiz öğe silindi.", text_color="#4ecca3")
        self.btn_clean.configure(state="normal")

    def flush_dns(self):
        try:
            subprocess.run(["ipconfig", "/flushdns"], creationflags=subprocess.CREATE_NO_WINDOW, check=True)
            self.status_label.configure(text="✅ DNS önbelleği başarıyla temizlendi!", text_color="#4ecca3")
        except Exception:
            self.status_label.configure(text="❌ DNS temizlenirken bir hata oluştu.", text_color="#ff4d4d")

if __name__ == "__main__":
    app = SystemOptimizerApp()
    app.mainloop()
