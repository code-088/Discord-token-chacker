#NYOXS SUNAR
import requests
import customtkinter as ctk
import threading

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("500x300")
        self.resizable(False, False)
        self.title("Paunf Token Checker")

        self.screen = ctk.CTkTextbox(self, height=200, width=490)
        self.screen.place(x=5, y=5)
        self.screen.configure(state="disabled")

        self.workButton = ctk.CTkButton(self,text="RECEIVE DATA",command=self.start_thread)
        self.workButton.place(x=180, y=260)

        self.tokenL = ctk.CTkLabel(self, text="TOKEN", font=("Arial", 15, "bold"))
        self.tokenL.place(x=10, y=220)

        self.tokenE = ctk.CTkEntry(self, width=415)
        self.tokenE.place(x=70, y=220)

        self.imza = ctk.CTkLabel(self,text="By nyoxs",font=("Arial", 10, "bold"),text_color="yellow")
        self.imza.place(x=450,y=275)

    def start_thread(self):
        threading.Thread(target=self.token_work).start()

    def token_work(self):
        token = self.tokenE.get()
        url = "https://discord.com/api/v9/users/@me"
        headers = {"Authorization": token}
        try:
            r = requests.get(url, headers=headers)
            if r.status_code == 200:
                data = r.json()
                username = data["username"]
                email = data.get("email", "Yok")
                phone = data.get("phone", "Yok")
                premium = data.get("premium_type", 0)

                if premium == 0:
                    nitro = "Yok ❌"
                elif premium == 1:
                    nitro = "Nitro Classic ⚡"
                elif premium == 2:
                    nitro = "Nitro Full 🚀"
                else:
                    nitro = "Bilinmiyor"

                result = f"""[VALID ✅]
Kullanıcı: {username}
Email: {email}
Telefon: {phone}
Nitro: {nitro}
Token: {token}
"""

            elif r.status_code == 401:
                result = f"[INVALID ❌]\nToken: {token}"

            else:
                result = f"[UNKNOWN ⚠️]\nKod: {r.status_code}"

        except Exception as e:
            result = f"[ERROR ❗]\n{e}"

        # 🔥 GUI'yi thread-safe güncelle
        self.screen.after(0, self.update_screen, result)
        self.save_data(result)
        self.tokenE.delete(0,"end")

    def update_screen(self, text):
        self.screen.configure(state="normal")
        self.screen.delete("0.0", "end")
        self.screen.insert("0.0", text)
        self.screen.configure(state="disabled")
    def save_data(self,data):
        with open("test.txt","a",encoding="utf-8") as s:
            s.write(data+"\n\n")
            s.close()

x = App()
x.mainloop()