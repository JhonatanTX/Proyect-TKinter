import tkinter as tk 
from tkinter import ttk, messagebox
from tkinter.font import BOLD
import utili.generic as utl
from forms.master.form_master_designer import MasterPanelDesigner

class FormRegisterDesigner:
    
    def registrar():
        pass

    def __init__(self):
        self.ventana = tk.Toplevel()                             #creamos la ventana a la asignamos a self.ventana
        self.ventana.title('Inicio de Sesion')                   #agregamos un titulo a la ventana
        self.ventana.geometry('800x500')                         #asignamos un tamaño a la ventana
        self.ventana.config(bg='#fcfcfc')                        #asignamos un fondo a la ventana
        self.ventana.resizable(width=0 , height=0)               #decimos que no se pueda minizar la ventana
        self.ventana.iconbitmap('./imagenes/logo.ico')
        utl.centrar_ventana(self.ventana,800,540)                                                                                                      #importamos centrar_ventana    
        logo = utl.leer_imagen('./imagenes/logoHD.png',(500,500)) 


        #FRAME LOGO REGISTER
        frmLogo = tk.Frame(self.ventana,bd = 0,width=250,relief=tk.SOLID,padx=10,pady= 10,bg='#F87474')
        frmLogo.pack(side='left',expand=tk.NO,fill=tk.BOTH)
        lblLogo = tk.Label(frmLogo, image=logo, bg= '#F87474')
        lblLogo.place(x=0,y=0,relwidth=1,relheight=1)      #(relwidth=1,relheight=1)  ocupe todo el tamaño que esta permitido por el frame

        #frame_form
        frmForm = tk.Frame(self.ventana,bd=0,relief=tk.SOLID,bg='#fcfcfc')
        frmForm.pack(side='right',expand=tk.YES,fill=tk.BOTH) 

        #frame_form_top
        frmFormTop = tk.Frame(frmForm,height=50,bd=0,relief=tk.SOLID,bg='black')
        frmFormTop.pack(side='top',fill=tk.X)
        title = tk.Label(frmFormTop,text='Registro de Usuario',font=('Times',25),fg='#666a88',bg='#fcfcfc',pady=50)
        title.pack(expand=tk.YES,fill=tk.BOTH)

        #frame_form_fill
        frmFormFill = tk.Frame(frmForm,height = 50,bd=0,relief=tk.SOLID,bg='#fcfcfc')
        frmFormFill.pack(side='bottom',expand=tk.YES,fill=tk.BOTH)

        lblNombre = tk.Label(frmFormFill,text='Nombre:',font=('Times',14),fg='black',bg='#fcfcfc',anchor='w')
        lblNombre.pack(fill=tk.X,padx=20)
        self.usuario = ttk.Entry(frmFormFill,font=('time',14))
        self.usuario.pack(fill=tk.X,padx=20)

        lblApellido = tk.Label(frmFormFill,text='Apellido:',font=('Times',14),fg='black',bg='#fcfcfc',anchor='w')
        lblApellido.pack(fill=tk.X,padx=20)
        self.apellido = ttk.Entry(frmFormFill,font=('time',14))
        self.apellido.pack(fill=tk.X,padx=20)

        lblPassword = tk.Label(frmFormFill,text='Contraseña:',font=('Times',14),fg='black',bg='#fcfcfc',anchor='w')
        lblPassword.pack(fill=tk.X,padx=20)
        self.password = ttk.Entry(frmFormFill,font=('time',14))
        self.password.pack(fill=tk.X,padx=20)
        self.password.config(show='*')

        lblConfirmacion = tk.Label(frmFormFill,text='Confirmar:',font=('Times',14),fg='black',bg='#fcfcfc',anchor='w')
        lblConfirmacion.pack(fill=tk.X,padx=20,)
        self.confirmation = ttk.Entry(frmFormFill,font=('time',14))
        self.confirmation.pack(fill=tk.X,padx=20)
        self.confirmation.config(show='*')
    
        lblTelefono = tk.Label(frmFormFill,text='Telefono:',font=('Times',14),fg='black',bg='#fcfcfc',anchor='w')
        lblTelefono.pack(fill=tk.X,padx=20)
        self.telefono = ttk.Entry(frmFormFill,font=('time',14))
        self.telefono.pack(fill=tk.X,padx=20)

        lblCorreo = tk.Label(frmFormFill,text='Correo Electrico:',font=('Times',14),fg='black',bg='#fcfcfc',anchor='w')
        lblCorreo.pack(fill=tk.X,padx=20)
        self.correo = ttk.Entry(frmFormFill,font=('time',14))
        self.correo.pack(fill=tk.X,padx=20)


        registrar = tk.Button(frmFormFill,text='Registrar',font=('Times',13,BOLD),bg ='#F87474',fg='WHITE',bd=0,command=self.registrar)
        registrar.pack(fill='x',padx=20,pady=20)
        registrar.bind('<Return>',(lambda event : self.registrar()))


        self.ventana.mainloop()  
    