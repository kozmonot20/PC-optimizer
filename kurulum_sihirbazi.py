import os
import shutil
import subprocess
import sys
import tkinter as tk
from tkinter import filedialog, messagebox

def kaynak_yolu(goreceli_yol):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, goreceli_yol)

class KurulumSihirbazi(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("TurboClean Pro - Kurulum Sihirbazı")
        self.geometry("480x320")
        self.resizable(False, False)
        self.configure(bg="#1e1e1e")

        self.kurulum_dizini = tk.StringVar(value=os.path.join(os.environ["LOCALAPPDATA"], "TurboCleanPro"))
        self.masaustu_kisayol = tk.BooleanVar(value=True)

        # Başlık
        tk.Label(self, text="TurboClean Pro Kurulumuna Hoş Geldiniz", font=("Segoe UI", 14, "bold"), bg="#1e1e1e", fg="white").pack(pady=(20, 5))
        tk.Label(self, text="Bu sihirbaz programı bilgisayarınıza kuracaktır.", font=("Segoe UI", 9), bg="#1e1e1e", fg="#aaaaaa").pack(pady=(0, 20))

        # Klasör Seçimi
        frame_dir = tk.Frame(self, bg="#1e1e1e")
        frame_dir.pack(fill="x", padx=30, pady=10)
        tk.Label(frame_dir, text="Kurulum Klasörü:", font=("Segoe UI", 10), bg="#1e1e1e", fg="white").pack(anchor="w")
        
        entry_frame = tk.Frame(frame_dir, bg="#1e1e1e")
        entry_frame.pack(fill="x", pady=5)
        tk.Entry(entry_frame, textvariable=self.kurulum_dizini, width=42, bg="#2d2d2d", fg="white", relief="flat").pack(side="left", ipady=4)
        tk.Button(entry_frame, text="Gözat...", command=self.klasor_sec, bg="#3a3a3a", fg="white", relief="flat").pack(side="right", padx=(5, 0), ipady=2)

        # Seçenekler
        tk.Checkbutton(self, text="Masaüstüne kısayol oluştur", variable=self.masaustu_kisayol, bg="#1e1e1e", fg="white", selectcolor="#2d2d2d", activebackground="#1e1e1e", activeforeground="white").pack(anchor="w", padx=30, pady=10)

        # Kur Butonu
        tk.Button(self, text="Kurulumu Başlat", command=self.kurulumu_yap, font=("Segoe UI", 11, "bold"), bg="#0078d7", fg="white", relief="flat", width=20, height=2).pack(pady=20)

    def klasor_sec(self):
        secilen = filedialog.askdirectory()
        if secilen:
            self.kurulum_dizini.set(os.path.join(secilen, "TurboCleanPro"))

    def kisayol_olustur(self, hedef_exe, hedef_klasor):
        masaustu = os.path.join(os.path.expanduser("~"), "Desktop")
        kisayol_yolu = os.path.join(masaustu, "TurboClean Pro.lnk")
        ps_komutu = (
            f'$s=(New-Object -COM WScript.Shell).CreateShortcut("{kisayol_yolu}");'
            f'$s.TargetPath="{hedef_exe}";'
            f'$s.WorkingDirectory="{hedef_klasor}";'
            f'$s.Save()'
        )
        subprocess.run(["powershell", "-NoProfile", "-Command", ps_komutu], creationflags=subprocess.CREATE_NO_WINDOW, check=True)

    def kurulumu_yap(self):
        hedef_klasor = self.kurulum_dizini.get()
        try:
            os.makedirs(hedef_klasor, exist_ok=True)
            
            kaynak_exe = kaynak_yolu("optimizer.exe")
            hedef_exe = os.path.join(hedef_klasor, "optimizer.exe")
            shutil.copy2(kaynak_exe, hedef_exe)

            if self.masaustu_kisayol.get():
                self.kisayol_olustur(hedef_exe, hedef_klasor)

            messagebox.showinfo("Başarılı", "Kurulum başarıyla tamamlandı!")
            self.destroy()
        except Exception as e:
            messagebox.showerror("Hata", f"Kurulum sırasında bir hata oluştu:\n{e}")

if __name__ == "__main__":
    app = KurulumSihirbazi()
    app.mainloop()
