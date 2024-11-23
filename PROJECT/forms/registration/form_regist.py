import tkinter as tk
from tkinter import ttk,messagebox
from tkinter.font import BOLD
import utili.generic as utl
from forms.master.form_master_designer import MasterPanelDesigner
from forms.registration.form_regist_designer import FormRegisterDesigner
import pyodbc

class FormRegister(FormRegisterDesigner):
    def __init__(self):
        try:
            self.conexion = pyodbc.connect('DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost;DATABASE=HOME_SERVICE;UID=sa;PWD=123456789;TrustServerCertificate=yes' )
            print('Conexión exitosa')
        except Exception as e:
            print(f'Error al conectarse: {str(e)}')
        
        super().__init__()

    def registrar(self):
        nombre     = self.usuario.get() 
        apellido   = self.apellido.get() 
        contraseña = self.password.get() 
        telefono   = self.telefono.get()
        email      = self.correo.get() 
        insercionDeUsuarios = [nombre,apellido,contraseña,telefono,email]
        if nombre and apellido and contraseña and telefono and email:
            if(self.isConfirmationPassword() == True):
                self.cursorInsert = self.conexion.cursor()
                self.cursorInsert.execute('INSERT INTO USUARIO(Nombre,Apellido,Contraseña,Telefono,Email) VALUES (?,?,?,?,?)',insercionDeUsuarios)

                self.cursorInsert.commit()
                self.cursorInsert.close()
                messagebox.showinfo(message='Se registro el usuario',title = 'Mensaje')
                self.ventana.destroy()
        else:
            messagebox.showerror(message='Porfavor rellene todos los registros', title = 'Mensaje')                   

    def isConfirmationPassword(self):
        status = True
        if(self.password.get() != self.confirmation.get()):
            status = False
            messagebox.showerror(message='La contrañesa no inciden por favor verifica el registro', title = 'Mensaje')
            self.password.delete(0,tk.END)
            self.confirmation.delete(0,tk.END)
        return status

