import tkinter as tk 
from tkinter import ttk, messagebox
from tkinter.font import BOLD
import utili.generic as utl
from forms.master.form_master_designer import MasterPanelDesigner

class FormLoginDesigner:

    def esUsuario(self):
        pass

    def userRegister(self):
        pass    

    def __init__(self):
        self.ventana = tk.Tk()                                   #creamos la ventana a la asignamos a self.ventana
        self.ventana.title('Inicio de Sesion')                   #agregamos un titulo a la ventana
        self.ventana.geometry('780x480')                         #asignamos un tamaño a la ventana
        self.ventana.config(bg='#fcfcfc')                        #asignamos un fondo a la ventana
        self.ventana.resizable(width=0 , height=0)               #decimos que no se pueda minizar la ventana
        self.ventana.iconbitmap('./imagenes/logo.ico')
        utl.centrar_ventana(self.ventana,780,480)                #importamos centrar_ventana        
        logo = utl.leer_imagen('./imagenes/logoHD.png',(500,500)) 

        #CREACION DE FRAME LOGO
        frmlogo = tk.Frame(self.ventana,bd = 0,width=370,relief=tk.SOLID,padx=10,pady= 10,bg='#3a7ff6')
        frmlogo.pack(side='left',expand=tk.NO,fill=tk.BOTH)
        
        label = tk.Label(frmlogo, image=logo, bg= '#3a7ff6')
        label.place(x=0,y=0,relwidth=1,relheight=1)      #(relwidth=1,relheight=1)  ocupe todo el tamaño que esta permitido por el frame

        #CREACION DE FRAME FORMULARIO
        frmFormulario = tk.Frame(self.ventana,bd=0,relief=tk.SOLID,bg='#fcfcfc')
        frmFormulario.pack(side='right',expand=tk.YES,fill=tk.BOTH) 

        #CREACION DEL FRAME FORMULARIO-ARRIBA
        frmFormArriba = tk.Frame(frmFormulario,height=50,bd=0,relief=tk.SOLID,bg='black')
        frmFormArriba.pack(side='top',fill=tk.X)

        titulo = tk.Label(frmFormArriba,text='Inicio de Sesion',font=('Times',30),fg='#666a88',bg='#fcfcfc',pady=50)
        titulo.pack(expand=tk.YES,fill=tk.BOTH)

        #CREACION DE FORMULARIO PARA LLENADO
        frmFormLlenado = tk.Frame(frmFormulario,height = 50,bd=0,relief=tk.SOLID,bg='#fcfcfc')
        frmFormLlenado.pack(side='bottom',expand=tk.YES,fill=tk.BOTH)

        lblUsuario = tk.Label(frmFormLlenado,text='Usuario:',font=('Times',14),fg='black',bg='#fcfcfc',anchor='w')
        lblUsuario.pack(fill=tk.X,padx=20,pady=5)
        self.usuario = ttk.Entry(frmFormLlenado,font=('time',14))
        self.usuario.pack(fill=tk.X,padx=20,pady=10)

        lblPassword = tk.Label(frmFormLlenado,text='Contraseña:',font=('Times',14),fg='black',bg='#fcfcfc',anchor='w')
        lblPassword.pack(fill=tk.X,padx=20,pady=5)
        self.password = ttk.Entry(frmFormLlenado,font=('time',14))
        self.password.pack(fill=tk.X,padx=20,pady=10)
        self.password.config(show='*')

        inicio = tk.Button(frmFormLlenado,text='Iniciar sesion',font=('Times',15,BOLD),bg='blue',bd=0,fg='#fff',command=self.esUsuario)
        inicio.pack(fill=tk.X,padx=20,pady=20)
        inicio.bind('<Return>',(lambda event: self.esUsuario()))

        registrar = tk.Button(frmFormLlenado,text='Registrar usuario',font=('Times',13,BOLD),bg ='white',fg='blue',bd=0,command=self.userRegister)
        registrar.pack(fill='x',padx=20,pady=20)
        registrar.bind('<Return>',(lambda event : self.userRegister()))


        self.ventana.mainloop()     