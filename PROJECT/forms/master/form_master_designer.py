import tkinter as tk 
from tkinter import font

import utili.generic as utl


class MasterPanelDesigner(tk.Tk):

    def mostrarInfoInicio(self):
        pass
    def mostrarInfoCategoria(self):
        pass
    def mostrarInfoPersonal(self):
        pass
    def mostrarInfoContratar(self):
        pass
    def mostrarInfoPago(self):
        pass


    def __init__(self):

        super().__init__()
        self.attributes('-fullscreen', True)
        self.menuIm      = utl.leer_imagen('./imagenes/MenuHD.png',(20,20))
        self.inicioIm    = utl.leer_imagen('./imagenes/CasaHD.png',(50,50))
        self.categoriaIm = utl.leer_imagen('./imagenes/CategoriaHD.png',(50,50))
        self.perfilIm = utl.leer_imagen('./imagenes/perfil.png',(50,50))
        self.contratarIm = utl.leer_imagen('./imagenes/contratar.png',(50,40))
        self.infoIm      = utl.leer_imagen('./imagenes/masInfo.png',(50,50))
        self.salirIm     = utl.leer_imagen('./imagenes/SalirHD.png',(50,50))
        self.iconbitmap('./imagenes/logo.ico',)
        self.config_window()
        self.paneles()
        self.controlesBarraSuperior()
        self.controlesMenuLateral()

        
    def config_window(self):
        self.title('HOME SERVICE')
        w,h = 1024,600
        utl.centrar_ventana(self,w,h)

    def paneles(self):
        # CREAR BARRA SUPERIOR
        self.frmBarraSuperior = tk.Frame(self,bg='#1f2329', height=50)
        self.frmBarraSuperior.pack(side = 'top',fill = 'both')
        # MENU LATERAL
        self.frmMenuLateral   = tk.Frame(self,bg='#2a3138',width= 300)
        self.frmMenuLateral.pack(side='left',fill='both')
        # PANEL PRINCIPAL
        self.frmPrincipal     = tk.Frame(self,bg='#1f2329')
        self.frmPrincipal.pack(side='right',fill='both',expand=1)
    
    def controlesBarraSuperior(self):
        # BOTON DE TITULO -------------
        self.btnTitulo = tk.Button(self.frmBarraSuperior,image=self.menuIm,bd= 0,bg='#1f2329',fg='white')
        self.btnTitulo.pack(side='left',padx=20)
        # LABEL DE TITULO
        self.lblTitulo = tk.Label(self.frmBarraSuperior,text='HomeServices',bg='#1f2329',fg='#3a7ff6',font=('Times',20,font.BOLD),width=10)
        self.lblTitulo.pack(side='left',pady = 10)
        #LABEL INFORMACION
        self.entInfo   = tk.Entry(self.frmBarraSuperior,bg='#1f2329',fg='#fff',font=('Times',15),width=15)
        self.entInfo.pack(side='right')
        '''self.entInfo.insert(0,self.us)'''
        self.lblInfo   = tk.Label(self.frmBarraSuperior,text='Usuario:')
        self.lblInfo.config(bg='#1f2329',fg='#fff',font=('Times',15),width=20)
        self.lblInfo.pack(side='right')

    
    #def deslizarMenu(self):
        #ALTERAR LA VISIBILIDAD DEL MENU
    #   if self.frmMenuLateral.winfo_ismapped():
    #      self.frmMenuLateral.pack_forget()
    # else:
    #    self.frmMenuLateral.pack(side='left',fill='both')       

    def controlesMenuLateral(self):
        #CREACIONES DE FRAMES
        #FRAME INICIO
        self.frmInicio    = tk.Frame(self.frmMenuLateral,bg='#2a3138',width=300,height=100)
        self.frmInicio.pack(side='top',fill='both',expand=0)
        #FRAME CATEGORIA
        self.frmCategoria = tk.Frame(self.frmMenuLateral,bg='#2a3138',width=300,height=100)
        self.frmCategoria.pack(fill='both',expand=0)
        #FRAME PERSONAL
        self.frmPersonal  = tk.Frame(self.frmMenuLateral,bg='#2a3138',width=300,height=100)
        self.frmPersonal.pack(fill='both',expand=0)
        #FRAME CONTRATO
        self.frmContrato  = tk.Frame(self.frmMenuLateral,bg='#2a3138',width=300,height=100)
        self.frmContrato.pack(fill='both',expand=0)
        #FRAME PAGO
        self.frmInformacion = tk.Frame(self.frmMenuLateral,bg='#2a3138',width=300,height=100)
        self.frmInformacion.pack(fill='both',expand=0)
        #FRAME SALIR
        self.frmSalir     = tk.Frame(self.frmMenuLateral,bg='#2a3138',width=300,height=100)
        self.frmSalir.pack(side='bottom',fill='both',expand=0)
        

        #BOTONES DEL MENU LATERAL
        self.btnInicio    = tk.Button(self.frmInicio,command=self.mostrarInfoInicio)
        self.btnCategoria = tk.Button(self.frmCategoria,command=self.mostrarInfoCategoria)
        self.btnPersonal  = tk.Button(self.frmPersonal,command=self.mostrarInfoPersonal)
        self.btnContratar = tk.Button(self.frmContrato,command=self.mostrarInfoContratar)
        self.btnInformacion    = tk.Button(self.frmInformacion,command=self.mostrarInformacion)
        self.btnSalir     = tk.Button(self.frmSalir,command=self.destroy)

        buttonsInfo = [
            ('Inicio',self.inicioIm,self.btnInicio),
            ('Categoria',self.categoriaIm,self.btnCategoria),
            ('Personal Disponible',self.perfilIm,self.btnPersonal),
            ('Contratar',self.contratarIm,self.btnContratar),
            ('Mas Informacion',self.infoIm,self.btnInformacion),
            ('Salir',self.salirIm,self.btnSalir),
        ]

        for text,image,button in buttonsInfo:
            self.configButtonsMenu(text,image,button)


    def configButtonsMenu(self,text,image,button):
        button.config(image=image ,compound='left',text=text,fg='White',bg='#2a3138',font=('Times',18),bd=0,padx=30,anchor='w')
        button.pack(fill = 'both',expand = 0)
        self.pasarMouse(button)

    def pasarMouse(self,button):
        button.bind('<Enter>',lambda event: self.mouseEncima(event,button))
        button.bind('<Leave>',lambda event: self.mouseAfuera(event,button))

    def mouseEncima(self,event,button):
        button.config(bg= '#3a7ff6',fg= 'white')

    def mouseAfuera(self,event,button):
        button.config(bg= '#2a3138',fg= 'white') 



