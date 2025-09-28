import customtkinter
from PIL import Image

customtkinter.set_appearance_mode("light")
app = customtkinter.CTk()
app.geometry("400x300")
app.title("HELALABOYS V 13.37")
app.configure(fg_color="#22b14c") 

def attack():
    if attack_button.cget("text") == "SEND ATTACK":
        attack_button.configure(text="ATTACKING...")
    else:
        attack_button.configure(text="SEND ATTACK")


ip_textbox = textbox = customtkinter.CTkTextbox(app, width=170, height=30)
ip_textbox.insert("0.0", "Enter IP address here...")
ip_textbox.place(relx=0.7, rely=0.25, anchor=customtkinter.CENTER)

port_textbox = customtkinter.CTkTextbox(app,width=170, height=30)
port_textbox.insert("0.0", "Enter Port number here...")
port_textbox.place(relx=0.7, rely=0.4, anchor=customtkinter.CENTER)

request_type = customtkinter.CTkOptionMenu(app,width=170, height=30 ,values=["HTTP/HTTPS FLOOD", "TCP/UDP FLOOD"])
request_type.place(relx=0.7, rely=0.55, anchor=customtkinter.CENTER)

attack_button = customtkinter.CTkButton(app, width=170, height=30, text="SEND ATTACK", command=attack)
attack_button.place(relx=0.7, rely=0.7, anchor=customtkinter.CENTER)

helala_image = customtkinter.CTkImage(light_image=Image.open("./images/helala.jpg"),
                                  dark_image=Image.open("./images/helala.jpg"),
                                  size=(150, 150))
final_helala_image = customtkinter.CTkLabel(app, image=helala_image, text="")
final_helala_image.place(relx=0.25, rely=0.45, anchor=customtkinter.CENTER)

app.mainloop()
