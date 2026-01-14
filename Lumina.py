import customtkinter as ctk
import psutil

class LuminaApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Lumina")
        self.geometry("350x600")

        self.barra_ram = ctk.CTkProgressBar(self, width=300)
        self.barra_ram.pack(pady=20)
        
        self.texto_ram = ctk.CTkLabel(self, text="RAM: 0%", font=("Arial", 16))
        self.texto_ram.pack()

        self.actualizar()

    def obtener_color_ram(self, porcentaje):
        if porcentaje < 50:
            return "#1F538D"
        elif porcentaje < 80:
            return "#e67e22"
        else:
            return "#c0392b"

    def actualizar(self):
        uso_ram = psutil.virtual_memory().percent
        self.barra_ram.set(uso_ram / 100)
        self.texto_ram.configure(text=f"RAM: {uso_ram}%")
        
        color_nuevo = self.obtener_color_ram(uso_ram)
        self.barra_ram.configure(progress_color=color_nuevo)
        
        self.after(1000, self.actualizar)

if __name__ == "__main__":
    app = LuminaApp()
    app.mainloop()