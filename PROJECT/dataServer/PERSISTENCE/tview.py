import pyodbc


class TView:
    def __init__(self):
        try:
            self.conexion = pyodbc.connect('DRIVER={ODBC Driver 18 for SQL Server};SERVER=localhost;DATABASE=HOME_SERVICE;UID=sa;PWD=123456789;TrustServerCertificate=yes' )
            print('Conexión exitosa')
        except Exception as e:
            print(f'Error al conectarse: {str(e)}')


    def consultaRegistro(self,usuario):
        cursor = self.conexion.cursor()
        cursor.execute('''
        SELECT 
        ROW_NUMBER() OVER (ORDER BY p.Nombre) AS Id,
        u.Nombre,p.Nombre,p.Apellido,c.Especialidad
            FROM 
                PERSONAL p
            JOIN 
                CATEGORIA c ON p.CategoriaId = c.CategoriaId
            JOIN 
                CONTRATO co ON p.PersonalId = co.PersonalId
            JOIN 
                USUARIO u ON co.UsuarioId = u.UsuarioId


            WHERE 
                u.Nombre = ?''', usuario)

        datos = cursor.fetchall()
        cursor.close()
        return datos
        



