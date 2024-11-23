import pyodbc

def conexionSql():
    try:
        conexion = pyodbc.connect('DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost;DATABASE=HOME_SERVICE;UID=sa;PWD=123456789;TrustServerCertificate=yes' )
        print('Conexión exitosa')
        return conexion
    except Exception as e:
        print(f'Error al conectarse: {str(e)}')
        return None
    
def createTables():
    conexion = conexionSql()
    try:
        cursor = conexion.cursor()
        
        createTableCategoria ='''
                CREATE TABLE CATEGORIA(
                    CategoriaId INTEGER PRIMARY KEY IDENTITY(1,1),
                    Especialidad VARCHAR(50)
                );'''

        createTablePersonal = '''
                CREATE TABLE PERSONAL(
                    PersonalId INTEGER PRIMARY KEY IDENTITY(1,1),
                    Nombre VARCHAR(50),
                    Apellido VARCHAR(50),
                    Edad INTEGER,
                    Experiencia INTEGER,
                    Telefono INTEGER,
                    Email VARCHAR(60),
                    Distrito VARCHAR(60),
                    CategoriaId INTEGER,
                    FOREIGN KEY (CategoriaId) REFERENCES CATEGORIA(CategoriaId)
                );'''

        createTableUsuario = '''
                CREATE TABLE USUARIO(
                    UsuarioId INTEGER PRIMARY KEY IDENTITY(1,1),
                    Nombre VARCHAR(50),
                    Apellido VARCHAR(50),
                    Contraseña VARCHAR(50),
                    Telefono VARCHAR(10),
                    Email VARCHAR(40)
                );'''

        createTableTarjeta ='''
                CREATE TABLE TARJETA(
                    TarjetaId INTEGER PRIMARY KEY IDENTITY(1,1),
                    Numero INTEGER,
                    MesVencimiento INTEGER,
                    AñoVencimiento INTEGER,
                    Cvv INTEGER,
                    UsuarioId INTEGER,
                    FOREIGN KEY (UsuarioId) REFERENCES USUARIO(UsuarioId)
                );'''

        createTablePago = '''
                CREATE TABLE PAGO(
                    PagoId INTEGER PRIMARY KEY IDENTITY(1,1),
                    Coste INTEGER,
                    Fecha DATE,
                    UsuarioId INTEGER,
                    FOREIGN KEY (UsuarioId) REFERENCES USUARIO(UsuarioId)
                );'''

        createTableContrato = '''
                CREATE TABLE CONTRATO(
                    ContratoId INTEGER PRIMARY KEY IDENTITY(1,1),
                    UsuarioId INTEGER,
                    PersonalId INTEGER,
                    FOREIGN KEY (UsuarioId) REFERENCES USUARIO(UsuarioId),
                    FOREIGN KEY (PersonalId) REFERENCES PERSONAL(PersonalId)
                );'''

        cursor.execute(createTableCategoria)
        print('Tabla CATEGORIA creada correctamente')

        cursor.execute(createTablePersonal)
        print('Tabla PERSONAL creada correctamente')

        cursor.execute(createTableUsuario)
        print('Tabla USUARIO creada correctamente')

        cursor.execute(createTableTarjeta)
        print('Tabla TARJETA creada correctamente')

        cursor.execute(createTablePago)
        print('Tabla PAGO creada correctamente')

        cursor.execute(createTableContrato)
        print('Tabla CONTRATO creada correctamente')

        conexion.commit()
        print('Tablas creadas correctamente')

    except Exception as e:
        conexion.rollback()
        print(f'Hubo un error al crear las tablas: {str(e)}')

    finally:
        cursor.close()

'''conexionSql()
createTables()'''