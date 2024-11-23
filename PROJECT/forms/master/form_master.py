import tkinter as tk
from tkinter import ttk ,messagebox
from forms.master.form_master_designer import MasterPanelDesigner
from tkinter.font import BOLD
import utili.generic as utl
import pyodbc
from datetime import datetime
from dataServer.PERSISTENCE.tview import TView

class MasterPanel(MasterPanelDesigner):
    def __init__(self,usuario):
        super().__init__()
        self.usuario = usuario
        self.entInfo.insert(0,self.usuario)
        self.entInfo.configure(state='disable')
        try:
            self.conexion = pyodbc.connect('DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost;DATABASE=HOME_SERVICE;UID=sa;PWD=123456789;TrustServerCertificate=yes' )
            print('Conexión exitosa')
        except Exception as e:
            print(f'Error al conectarse: {str(e)}')
        self.imagenes()
        self.mostrarInfoInicio()    

    def imagenes(self):
        self.limpiezaIm      = utl.leer_imagen('./imagenes/limpieza.png',(400,236))
        self.plomeriaIm      = utl.leer_imagen('./imagenes/plomeria.png',(400,236))
        self.electricidadIm  = utl.leer_imagen('./imagenes/electricidad.png',(400,236))
        self.carpinteriaIm   = utl.leer_imagen('./imagenes/carpinteria.png',(400,236))
        self.pinturaIm   = utl.leer_imagen('./imagenes/pintura.png',(400,236))
        self.jardineriaIm    = utl.leer_imagen('./imagenes/jardineria.png',(400,236))
        self.cerrajeriaIm    = utl.leer_imagen('./imagenes/cerrajeria.png',(400,236))
        self.plagasIm        = utl.leer_imagen('./imagenes/plagas.png',(400,236))
        self.seguridadIm     = utl.leer_imagen('./imagenes/seguridad.png',(400,236))
        self.persona1Im     = utl.leer_imagen('./imagenes/persona1.png',(200,256))
        self.persona2Im     = utl.leer_imagen('./imagenes/persona2.png',(200,256))
        self.persona3Im     = utl.leer_imagen('./imagenes/persona3.png',(200,256))
        self.persona4Im     = utl.leer_imagen('./imagenes/persona4.png',(200,256))
        self.persona5Im     = utl.leer_imagen('./imagenes/persona5.png',(200,256))
        self.persona6Im     = utl.leer_imagen('./imagenes/persona6.png',(200,256))
        self.infoPersona1Im     = utl.leer_imagen('./imagenes/infopersona1.png',(400,209))
        self.infoPersona2Im     = utl.leer_imagen('./imagenes/infopersona2.png',(400,209))
        self.infoPersona3Im     = utl.leer_imagen('./imagenes/infopersona3.png',(400,209))
        self.infoPersona4Im     = utl.leer_imagen('./imagenes/infopersona4.png',(400,209))
        self.infoPersona5Im     = utl.leer_imagen('./imagenes/infopersona5.png',(400,209))
        self.infoPersona6Im     = utl.leer_imagen('./imagenes/infopersona6.png',(400,209))
        self.portadaIm          = utl.leer_imagen('./imagenes/portada.png',(1195,800))




    def mostrarInfoInicio(self):
        self.btnInicio.bind('<Button-1>', lambda event : self.borrarContenido(event))
        #CREACION DE FRAMES
        self.frmPortada = tk.Frame(self.frmPrincipal,width=1230,height=820,bg='red')
        self.frmPortada.grid(row=0,column=0)
        #CREACION DE LABELS
        self.lblPortada = tk.Label(self.frmPortada,image=self.portadaIm)
        self.lblPortada.pack()


    def mostrarInfoCategoria(self):
        self.btnCategoria.bind('<Button-1>', lambda event : self.borrarContenido(event))
        
        #CREACION DE FRAMES
        self.frmLimpieza      = tk.Frame(self.frmPrincipal, bd=0, relief='solid', width=400, height=266, bg='white')
        self.frmPlomeria      = tk.Frame(self.frmPrincipal, bd=0, relief='solid', width=400, height=266, bg='white')
        self.frmElectricidad  = tk.Frame(self.frmPrincipal, bd=0, relief='solid', width=400, height=266, bg='white')
        self.frmCarpinteria   = tk.Frame(self.frmPrincipal, bd=0, relief='solid', width=400, height=266, bg='white')
        self.frmPintura       = tk.Frame(self.frmPrincipal, bd=0, relief='solid', width=400, height=266, bg='white')
        self.frmJardineria    = tk.Frame(self.frmPrincipal, bd=0, relief='solid', width=400, height=266, bg='white')
        self.frmCerrajeria    = tk.Frame(self.frmPrincipal, bd=0, relief='solid', width=400, height=266, bg='white')
        self.frmPlagas        = tk.Frame(self.frmPrincipal, bd=0, relief='solid', width=400, height=266, bg='white')
        self.frmSistSeguridad = tk.Frame(self.frmPrincipal, bd=0, relief='solid', width=400, height=266, bg='white')

        self.frmLimpieza.grid(row=0, column=0)
        self.frmPlomeria.grid(row=0, column=1)
        self.frmElectricidad.grid(row=0, column=2)
        self.frmCarpinteria.grid(row=1, column=0)
        self.frmPintura.grid(row=1, column=1)
        self.frmJardineria.grid(row=1, column=2)
        self.frmCerrajeria.grid(row=2, column=0)
        self.frmPlagas.grid(row=2, column=1)
        self.frmSistSeguridad.grid(row=2, column=2)

        #CREACION DE LABEL TITULO
        self.lblTLimpieza      = tk.Label(self.frmLimpieza,compound='top',image=self.limpiezaIm, text='Limpieza', font=('Times', 17, BOLD), fg='black',bg='white')
        self.lblTPlomeria      = tk.Label(self.frmPlomeria,compound='top',image=self.plomeriaIm, text='Plomeria', font=('Times', 17, BOLD), fg='black',bg='white')
        self.lblTElectricidad  = tk.Label(self.frmElectricidad,compound='top',image=self.electricidadIm, text='Electricidad', font=('Times', 17, BOLD), fg='black',bg='white')
        self.lblTCarpinteria   = tk.Label(self.frmCarpinteria,compound='top',image=self.carpinteriaIm, text='Carpinteria', font=('Times', 17, BOLD), fg='black',bg='white')
        self.lblTPintura       = tk.Label(self.frmPintura,compound='top',image=self.pinturaIm, text='Pintura', font=('Times', 17, BOLD), fg='black',bg='white')
        self.lblTJardineria    = tk.Label(self.frmJardineria,compound='top',image=self.jardineriaIm, text='Jardineria', font=('Times', 17, BOLD), fg='black',bg='white')
        self.lblTCerrajeria    = tk.Label(self.frmCerrajeria,compound='top',image=self.cerrajeriaIm, text='Cerrajeria', font=('Times', 17, BOLD), fg='black',bg='white')
        self.lblTPlagas        = tk.Label(self.frmPlagas,compound='top',image=self.plagasIm, text='Plagas', font=('Times', 17, BOLD), fg='black',bg='white')
        self.lblTSistSeguridad = tk.Label(self.frmSistSeguridad,compound='top',image=self.seguridadIm, text='Sistemas de Seguridad', font=('Times', 17, BOLD), fg='black',bg='white')
        
        self.lblTLimpieza.pack()
        self.lblTPlomeria.pack()
        self.lblTElectricidad.pack()
        self.lblTCarpinteria.pack()
        self.lblTPintura.pack(side='top')
        self.lblTJardineria.pack(side='top')
        self.lblTCerrajeria.pack(side='top')
        self.lblTPlagas.pack(side='top')
        self.lblTSistSeguridad.pack(side='top')

    
    def mostrarInfoPersonal(self):
        self.btnPersonal.bind('<Button-1>',lambda event:self.borrarContenido(event))
        #CREACION DE FRAMES
        self.frmPersona1 = tk.Frame(self.frmPrincipal, bd=0, relief='solid', width=620, height=276, bg='#2a3138')
        self.frmPersona2 = tk.Frame(self.frmPrincipal, bd=0, relief='solid', width=620, height=276, bg='#2a3138')
        self.frmPersona3 = tk.Frame(self.frmPrincipal, bd=0, relief='solid', width=620, height=276, bg='#2a3138')
        self.frmPersona4 = tk.Frame(self.frmPrincipal, bd=0, relief='solid', width=620, height=276, bg='#2a3138')
        self.frmPersona5 = tk.Frame(self.frmPrincipal, bd=0, relief='solid', width=620, height=276, bg='#2a3138')
        self.frmPersona6 = tk.Frame(self.frmPrincipal, bd=0, relief='solid', width=620, height=276, bg='#2a3138')
        
        self.frmPersona1.grid(row=0, column=0)
        self.frmPersona2.grid(row=0, column=1)
        self.frmPersona3.grid(row=1, column=0)
        self.frmPersona4.grid(row=1, column=1)
        self.frmPersona5.grid(row=2, column=0)
        self.frmPersona6.grid(row=2, column=1)


        #CREACION DE PERSONA1
        self.frmImagen1 = tk.Frame(self.frmPersona1,relief='solid',width=200,height=266,bg='white')
        self.frmImagen1.pack(side='left',padx=5,pady=5)
        self.lblImagen1 = tk.Label(self.frmImagen1,image=self.persona1Im)
        self.lblImagen1.pack()
        self.frmInfo1 = tk.Frame(self.frmPersona1,relief='solid',width=400,height=210,bg='white')
        self.frmInfo1.pack(side='top',padx=5,pady=5)
        self.lblInfoPersona1 = tk.Label(self.frmInfo1,image=self.infoPersona1Im)
        self.lblInfoPersona1.pack(side='top')
        self.btnDisponible1 = tk.Button(self.frmPersona1,bg='skyblue',text='DISPONIBLE',font=('Times',12,BOLD),width=30)
        self.btnDisponible1.pack(side='bottom',expand=1)


        #CREACION DE PERSONA2
        self.frmImagen2 = tk.Frame(self.frmPersona2,relief='solid',width=200,height=266,bg='white')
        self.frmImagen2.pack(side='left',padx=5,pady=5)
        self.lblImagen2 = tk.Label(self.frmImagen2,image=self.persona2Im)
        self.lblImagen2.pack()        
        self.frmInfo2 = tk.Frame(self.frmPersona2,relief='solid',width=400,height=210,bg='white')
        self.frmInfo2.pack(side='top',padx=5,pady=5)
        self.lblInfoPersona2 = tk.Label(self.frmInfo2,image=self.infoPersona2Im)
        self.lblInfoPersona2.pack(side='top')
        self.btnDisponible2 = tk.Button(self.frmPersona2,bg='skyblue',text='DISPONIBLE',font=('Times',12,BOLD),width=30)
        self.btnDisponible2.pack(side='bottom',expand=1)


        #CREACION DE PERSONA3
        self.frmImagen3 = tk.Frame(self.frmPersona3,relief='solid',width=200,height=266,bg='white')
        self.frmImagen3.pack(side='left',padx=5,pady=5)
        self.lblImagen3 = tk.Label(self.frmImagen3,image=self.persona3Im)
        self.lblImagen3.pack()
        self.frmInfo3 = tk.Frame(self.frmPersona3,relief='solid',width=400,height=210,bg='white')
        self.frmInfo3.pack(side='top',padx=5,pady=5)
        self.lblInfoPersona3 = tk.Label(self.frmInfo3,image=self.infoPersona3Im)
        self.lblInfoPersona3.pack(side='top')
        self.btnDisponible3 = tk.Button(self.frmPersona3,bg='skyblue',text='DISPONIBLE',font=('Times',12,BOLD),width=30)
        self.btnDisponible3.pack(side='bottom',expand=1)        
        
        #CREACION DE PERSONA4
        self.frmImagen4 = tk.Frame(self.frmPersona4,relief='solid',width=200,height=266,bg='white')
        self.frmImagen4.pack(side='left',padx=5,pady=5)
        self.lblImagen4 = tk.Label(self.frmImagen4,image=self.persona4Im)
        self.lblImagen4.pack()
        self.frmInfo4 = tk.Frame(self.frmPersona4,relief='solid',width=400,height=210,bg='white')
        self.frmInfo4.pack(side='top',padx=5,pady=5)
        self.lblInfoPersona4 = tk.Label(self.frmInfo4,image=self.infoPersona4Im)
        self.lblInfoPersona4.pack(side='top')
        self.btnDisponible4 = tk.Button(self.frmPersona4,bg='skyblue',text='DISPONIBLE',font=('Times',12,BOLD),width=30)
        self.btnDisponible4.pack(side='bottom',expand=1)   


        #CREACION DE PERSONA5
        self.frmImagen5 = tk.Frame(self.frmPersona5,relief='solid',width=200,height=266,bg='white')
        self.frmImagen5.pack(side='left',padx=5,pady=5)
        self.lblImagen5 = tk.Label(self.frmImagen5,image=self.persona5Im)
        self.lblImagen5.pack()
        self.frmInfo5 = tk.Frame(self.frmPersona5,relief='solid',width=400,height=210,bg='white')
        self.frmInfo5.pack(side='top',padx=5,pady=5)
        self.lblInfoPersona5 = tk.Label(self.frmInfo5,image=self.infoPersona5Im)
        self.lblInfoPersona5.pack(side='top')
        self.btnDisponible5 = tk.Button(self.frmPersona5,bg='skyblue',text='DISPONIBLE',font=('Times',12,BOLD),width=30)
        self.btnDisponible5.pack(side='bottom',expand=1)   
        

        #CREACION DE PERSONA6
        self.frmImagen6 = tk.Frame(self.frmPersona6,relief='solid',width=200,height=266,bg='white')
        self.frmImagen6.pack(side='left',padx=5,pady=5)
        self.lblImagen6 = tk.Label(self.frmImagen6,image=self.persona6Im)
        self.lblImagen6.pack()
        self.frmInfo6 = tk.Frame(self.frmPersona6,relief='solid',width=400,height=210,bg='white')
        self.frmInfo6.pack(side='top',padx=5,pady=5)    
        self.lblInfoPersona6 = tk.Label(self.frmInfo6,image=self.infoPersona6Im)
        self.lblInfoPersona6.pack(side='top')
        self.btnDisponible6 = tk.Button(self.frmPersona6,bg='skyblue',text='DISPONIBLE',font=('Times',12,BOLD),width=30)
        self.btnDisponible6.pack(side='bottom',expand=1) 


    def mostrarInfoContratar(self):
        self.btnContratar.bind('<Button-1>',lambda event: self.borrarContenido(event))

        #CREACION DE LOS FRAMES PARA EL EMPLEADO
        self.frmContratar      = tk.LabelFrame(self.frmPrincipal,text='INFORMACION DEL CONTRATO',fg='white',bg='#1f2329',font=('Times',28,BOLD),relief='solid',width=1100,height=350)
        self.frmContratar.grid(row=0,column=0,padx=40,pady=20)

        self.frmInfoPersona    = tk.Frame(self.frmContratar,bg='#1f2329',width=700,height=350,relief='solid')
        self.frmInfoPersona.grid(row=0,column=0,padx=20,pady=5)

        self.frmImagenB        = tk.Frame(self.frmContratar,width=300,height=300,relief='solid',bg='#1f2329')
        self.frmImagenB.grid(row=0,column=1)

        self.frmInfoImagen     = tk.Frame(self.frmImagenB,width=230,height=250,relief='solid',bg='#1f2329')
        self.frmInfoImagen.grid(row=0,column=0,padx=20,pady=10)

        self.frmBotonContratar = tk.Frame(self.frmImagenB,width=70,height=30,relief='solid')
        self.frmBotonContratar.grid(row=1,column=0,padx=20,pady=10)


        #CREACION DE LABEL
        self.personaNombre    = tk.Label(self.frmInfoPersona,fg='white',bg='#1f2329',text='Nom. del Pers:',font=('Times',12,BOLD),width=10,anchor='w')
        self.personaNombre.grid(row=0,column=0,padx=20,pady=5)
        self.personaCategoria = tk.Label(self.frmInfoPersona,fg='white',bg='#1f2329',text='Categoria:',font=('Times',12,BOLD),width=10,anchor='w')
        self.personaCategoria.grid(row=1,column=0,padx=20,pady=5)
        self.personaEdad      = tk.Label(self.frmInfoPersona,fg='white',bg='#1f2329',text='Edad:',font=('Times',12,BOLD),width=10,anchor='w')
        self.personaEdad.grid(row=2,column=0,padx=20,pady=15)
        self.personaExp       = tk.Label(self.frmInfoPersona,fg='white',bg='#1f2329',text='Experiencia:',font=('Times',12,BOLD),width=10,anchor='w')
        self.personaExp.grid(row=3,column=0,padx=20,pady=5)
        self.personaDistrito  = tk.Label(self.frmInfoPersona,fg='white',bg='#1f2329',text='Distrito:',font=('Times',12,BOLD),width=10,anchor='w')
        self.personaDistrito.grid(row=4,column=0,padx=20,pady=5)
        self.personaCoste     = tk.Label(self.frmInfoPersona,fg='white',bg='#1f2329',text='Coste (S/.):',font=('Times',12,BOLD),width=10,anchor='w')
        self.personaCoste.grid(row=5,column=0,padx=20,pady=5)
        self.fechaContrato    = tk.Label(self.frmInfoPersona,fg='white',bg='#1f2329',text='Fech. de Contrato:',font=('Times',12,BOLD),width=10,anchor='w')
        self.fechaContrato.grid(row=6,column=0,padx=20,pady=5)
        
        #CREACION DE ENTRY
        self.cmbNombre = ttk.Combobox(self.frmInfoPersona,values=['Mario Alejandro Ruiz Gomez','Daniel Miguel Ramirez Marquez','Luciana Martinez Alvarado','Mateo Sanchez Mendoza','Carlos Gustavo Horna Galvez','Luisa Yadira Cruz Medina'],textvariable=tk.StringVar(),font=('Times',12,BOLD),width=58)
        self.cmbNombre.grid(row=0,column=1,padx=20,pady=5)
        self.cmbNombre.bind('<<ComboboxSelected>>', lambda event: self.llevadoDeLabel(event))

        self.entCategoria = tk.Entry(self.frmInfoPersona,font=('Times',12,BOLD),width=60,bg='gray')
        self.entCategoria.grid(row=1,column=1,padx=20,pady=5)
        self.entEdad      = tk.Entry(self.frmInfoPersona,font=('Times',12,BOLD),width=60,bg='gray')
        self.entEdad.grid(row=2,column=1,padx=20,pady=5)
        self.entExp       = tk.Entry(self.frmInfoPersona,font=('Times',12,BOLD),width=60,bg='gray')
        self.entExp.grid(row=3,column=1,padx=20,pady=5)
        self.entDistrito  = tk.Entry(self.frmInfoPersona,font=('Times',12,BOLD),width=60,bg='gray')
        self.entDistrito.grid(row=4,column=1,padx=20,pady=5)
        self.entCoste     = tk.Entry(self.frmInfoPersona,font=('Times',12,BOLD),width=60,bg='gray')
        self.entCoste.grid(row=5,column=1,padx=20,pady=5)
        self.entFecha     = tk.Entry(self.frmInfoPersona,font=('Times',12,BOLD),width=60,bg='gray')
        self.entFecha.grid(row=6,column=1,padx=20,pady=5)

        #CREACION DE LOS FRAMES PARA EL USUARIAO
        self.frmInfoUsuario = tk.LabelFrame(self.frmPrincipal,text='INFORMACION DEL USUARIO',fg='white',bg='#1f2329',font=('Times',28,BOLD),relief='solid',width=1100,height=300)
        self.frmInfoUsuario.grid(row=1,column=0,padx=40,pady=20)

        #CREACION DE LABELS PARA EL USUARIO
        self.lblUserNombre     = tk.Label(self.frmInfoUsuario,fg='white',bg='#1f2329',text='Nombre:',font=('Times',12,BOLD),width=10,anchor='w')
        self.lblUserNombre.grid(row=0,column=0,padx=20,pady=10)
        self.lblUserApellido   = tk.Label(self.frmInfoUsuario,fg='white',bg='#1f2329',text='Apellido:',font=('Times',12,BOLD),width=10,anchor='w')
        self.lblUserApellido.grid(row=1,column=0,padx=20,pady=10)
        self.lblNumTarjeta     = tk.Label(self.frmInfoUsuario,fg='white',bg='#1f2329',text='Num Tarjeta:',font=('Times',12,BOLD),width=10,anchor='w')
        self.lblNumTarjeta.grid(row=2,column=0,padx=20,pady=10)
        self.lblMesVencimiento = tk.Label(self.frmInfoUsuario,fg='white',bg='#1f2329',text='Mes de Venc.:',font=('Times',12,BOLD),width=10,anchor='w')
        self.lblMesVencimiento.grid(row=0,column=2,padx=20,pady=10)
        self.lblAñoVencimiento = tk.Label(self.frmInfoUsuario,fg='white',bg='#1f2329',text='Año de Venc.:',font=('Times',12,BOLD),width=10,anchor='w')
        self.lblAñoVencimiento.grid(row=1,column=2,padx=20,pady=10)
        self.lblCvv            = tk.Label(self.frmInfoUsuario,fg='white',bg='#1f2329',text='CVV:',font=('Times',12,BOLD),width=10,anchor='w')
        self.lblCvv.grid(row=2,column=2,padx=20,pady=10)

        #CREACION DE ENTRYS PARA EL USUARIO
        
        self.entUserNombre     = tk.Entry(self.frmInfoUsuario,font=('Times',12,BOLD),width=40,bg='gray')
        self.entUserNombre.grid(row=0,column=1,padx=20,pady=10)
        self.entUserApellido   = tk.Entry(self.frmInfoUsuario,font=('Times',12,BOLD),width=40,bg='gray')
        self.entUserApellido.grid(row=1,column=1,padx=20,pady=10)
        self.entNumTarjeta     = tk.Entry(self.frmInfoUsuario,font=('Times',12,BOLD),width=40,bg='gray')
        self.entNumTarjeta.grid(row=2,column=1,padx=20,pady=10)
        self.entMesVencimiento = tk.Entry(self.frmInfoUsuario,font=('Times',12,BOLD),width=40,bg='gray')
        self.entMesVencimiento.grid(row=0,column=3,padx=20,pady=10)
        self.entAñoVencimiento = tk.Entry(self.frmInfoUsuario,font=('Times',12,BOLD),width=40,bg='gray')
        self.entAñoVencimiento.grid(row=1,column=3,padx=20,pady=10)
        self.entCvv            = tk.Entry(self.frmInfoUsuario,font=('Times',12,BOLD),width=40,bg='gray')
        self.entCvv.grid(row=2,column=3,padx=20,pady=10)

        #CREACION DE BOTON DEL USUARIO
        self.btnContratarServicio = tk.Button(self.frmBotonContratar,text='CONTRATAR SERVICIO',font=('Times',14,BOLD),fg='white',bg='#1f2329',command=self.mandarTodoDB)
        self.btnContratarServicio.pack()


    def mostrarInformacion(self):
        self.btnInformacion.bind('<Button-1>',lambda event: self.borrarContenido(event))

        #CREACION DE FRAMES
        self.frmInformacion      = tk.LabelFrame(self.frmPrincipal,text='MIS CONTRATOS',fg='white',bg='#1f2329',font=('Times',28,BOLD),relief='solid',width=1100,height=600)
        self.frmInformacion.grid(row=0,column=0,padx=40,pady=20)
        
        self.frmBotones = tk.Frame(self.frmPrincipal,bg='#1f2329',width=900,height=60)
        self.frmBotones.grid(row=1,column=0,padx=40,pady=10)
        #CREACION DE BOTONES
        self.btnMostrar=tk.Button(self.frmBotones,text='Mostrar Registro',bg='white',font=('Times',15,BOLD),anchor='center',command=self.fMostrar)
        self.btnMostrar.grid(row=0,column=0,padx=40)

        #CREACION DEL TREE VIEW
        self.treeView = ttk.Treeview(self.frmInformacion,columns=('colum1','colum2','colum3','colum4','colum5'),height=30)

        self.treeView.column('#0',width=60)
        self.treeView.column('colum1',width=280)
        self.treeView.column('colum2',width=280)
        self.treeView.column('colum3',width=280)
        self.treeView.column('colum4',width=280)


        self.treeView.heading('#0',text='Id',anchor='center')
        self.treeView.heading('colum1',text='Usuario',anchor='center')
        self.treeView.heading('colum2',text='Nombre del Personal Contratado',anchor='center')
        self.treeView.heading('colum3',text='Apellido del Personal Contratado',anchor='center')
        self.treeView.heading('colum4',text='Especialidad',anchor='center')


        self.treeView.grid(row=0,column=0)
        
        
    def mandarInfoTarjetaDB(self):
        nombre      = self.usuario
        self.cursor = self.conexion.cursor()
        self.cursor.execute('SELECT UsuarioId FROM USUARIO WHERE Nombre=? ',(nombre))
        usuarioId   = int(self.cursor.fetchone()[0])

        numero  = int(self.entNumTarjeta.get())
        mes     = int(self.entMesVencimiento.get())
        año     = int(self.entAñoVencimiento.get())
        cvv     = int(self.entCvv.get())
        tarjeta = [numero,mes,año,cvv,usuarioId]
        self.cursor = self.conexion.cursor()
        self.cursor.execute('INSERT INTO TARJETA(Numero,MesVencimiento,AñoVencimiento,Cvv,UsuarioId) VALUES (?,?,?,?,?)',(tarjeta))
        self.cursor.commit()
        self.cursor.close()


    def mandarInfoPagoDB(self):
        nombre    = self.usuario
        coste     = int(self.entCoste.get())
        fecha     = self.entFecha.get()
        fechaD    = datetime.strptime(fecha, '%Y-%m-%d').date()

        self.cursor = self.conexion.cursor()
        self.cursor.execute('SELECT UsuarioId FROM USUARIO WHERE Nombre=? ',(nombre))
        usuarioId   = int(self.cursor.fetchone()[0])
        pago        =[coste,fechaD,usuarioId]
        self.cursor.execute('INSERT INTO PAGO(Coste,Fecha,UsuarioId) VALUES(?,?,?)',(pago))
        self.cursor.commit()
        self.cursor.close()


    def mandarInfoContratoDB(self):
        nombre      = self.usuario
        especialidad= self.entCategoria.get()
        self.cursor = self.conexion.cursor()
        self.cursor.execute('SELECT UsuarioId FROM USUARIO WHERE Nombre=? ',(nombre))
        usuarioId   = int(self.cursor.fetchone()[0])  
        self.cursor.execute('SELECT CategoriaId FROM CATEGORIA WHERE Especialidad=?',especialidad)  
        personalId  = int(self.cursor.fetchone()[0])
        self.cursor.execute('INSERT INTO CONTRATO(UsuarioId,PersonalId) VALUES (?,?)',(usuarioId,personalId))
        self.cursor.commit()
        self.cursor.close()


    def mandarTodoDB(self):
        nomb  = self.cmbNombre.get()
        cat   = self.entCategoria.get()
        edad  = self.entEdad.get()
        exp   = self.entExp.get()
        dist  = self.entDistrito.get()
        cost  = self.entCoste.get()
        fecha = self.entFecha.get()
        nu    = self.entUserNombre.get()
        au    = self.entUserApellido.get()
        tarj  = self.entNumTarjeta.get()
        mes   = self.entMesVencimiento.get()
        año   = self.entAñoVencimiento.get()
        cvv   = self.entCvv.get()

        if nomb and cat and edad and exp and dist and cost and fecha and nu and au and tarj and mes and año and cvv:
            self.mandarInfoTarjetaDB()
            self.mandarInfoPagoDB()
            self.mandarInfoContratoDB()
            messagebox.showinfo(message  = 'Se registro correctamente el personal contratado',title='Mensaje')
        else:
            messagebox.showerror(message = 'Porfavor registre todo los campos',title='Mensaje')


    def borrarContenido(self,event):
        for widget in self.frmPrincipal.winfo_children():
            widget.destroy()


    def llevadoDeLabel(self,event):
        nombrePersonas = [
                        ('Mario Alejandro Ruiz Gomez','Limpieza','42 años','26 años','Ate','122',self.persona1Im),
                        ('Daniel Miguel Ramirez Marquez','Electricista','35 años','13 años','Los Olivos','150',self.persona2Im),
                        ('Luciana Martinez Alvarado','Jardineria','36 años','8 años','San Miguel','90',self.persona3Im),
                        ('Mateo Sanchez Mendoza','Pintor','54 años','30 años','S.m.p','105',self.persona4Im),
                        ('Carlos Gustavo Horna Galvez','Plomeria','41 años','17 años','S.m.p','90',self.persona5Im),
                        ('Luisa Yadira Cruz Medina','Sistemas de Seguridad','37 años','9 años','Puente Piedra','170',self.persona6Im),                    
                        ]
        for nombre,cat,edad,exp,distrito,coste,imagen in nombrePersonas:
            if self.cmbNombre.get() == nombre:
                self.entCategoria.delete(0,tk.END)  
                self.entCategoria.insert(0,cat)
                
                self.entEdad.delete(0,tk.END) 
                self.entEdad.insert(0,edad) 
                
                self.entExp.delete(0,tk.END)  
                self.entExp.insert(0,exp)
                
                self.entDistrito.delete(0,tk.END)  
                self.entDistrito.insert(0,distrito)
                
                self.entCoste.delete(0,tk.END)  
                self.entCoste.insert(0,coste)
                

                for widget in self.frmInfoImagen.winfo_children():
                    widget.destroy()
                self.mostrarImagen = tk.Label(self.frmInfoImagen,image=imagen)  
                self.mostrarImagen.pack()
    

    def fMostrar(self):
        datos =TView().consultaRegistro(self.usuario)
        for row in datos:
            self.treeView.insert('','end',text=row[0],values=(row[1],row[2],row[3],row[4]))

    

    
    