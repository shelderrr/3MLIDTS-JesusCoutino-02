import tkinter as pantalla

ventana = pantalla.Tk()
ventana.title("Practica 02-PA")
lblNombre = pantalla.Label(text="Nombre: ")
lblNombre.place(x=50,y=70)
txtNombre = pantalla.Entry()
txtNombre.place(x=110,y=70)
ventana.geometry("250x250")

btnAceptar = pantalla.Button(ventana,text="Aceptar")
btnAceptar.place(x=50,y=100)
btnCancelar = pantalla.Button(ventana,text="Cancelar")
btnCancelar.place(x=110,y=100)

ventana.mainloop()
