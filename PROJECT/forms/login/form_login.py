import tkinter as tk
from tkinter import ttk,messagebox
from tkinter.font import BOLD
import utili.generic as utl
from forms.master.form_master import MasterPanel
from forms.login.form_login_designer import FormLoginDesigner
from forms.registration.form_regist import FormRegister
import pyodbc

class FormLogin(FormLoginDesigner):

    def __init__(self):
        try:
            self.conexion = pyodbc.connect('DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost;DATABASE=HOME_SERVICE;UID=sa;PWD=123456789;TrustServerCertificate=yes' )
            print('Conexión exitosa')
        except Exception as e:
            print(f'Error al conectarse: {str(e)}')
        super().__init__()



    def esUsuario(self):
        usuario = self.usuario.get()
        contraseña = self.password.get()

        self.cursorTraer = self.conexion.cursor()
        self.cursorTraer.execute('SELECT Contraseña FROM USUARIO WHERE Nombre = ?',(usuario))
        resultado = self.cursorTraer.fetchone()

        if resultado:
            dbContraseña = resultado[0]
            if dbContraseña == contraseña:
                self.ventana.destroy()
                MasterPanel(usuario).mainloop()
            else:
                messagebox.showerror(message = 'La contraseña es incorrecta, vuelva a intentarlo',title='Mensaje')
        else:
                messagebox.showerror(message = 'El usuario no existe por favor registrese',title='Mensaje')


    def userRegister(self):
        FormRegister()

