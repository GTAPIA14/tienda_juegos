Tienda de Juegos de Mesa

1. URL del proyecto:

   URL Publica (Render):

        https://tienda-juegos-wtzl.onrender.com
    
    URL Repositorio:

        https://github.com/GTAPIA14/tienda_juegos.git


2. Integrantes

    - Gohans Tapia Henriquez

3. Ejecución local

    git clone https://github.com/GTAPIA14/tienda_juegos.git

    cd tienda_juegos

    python -m venv venv
    
    .\venv\Scripts\Activate.ps1

    Instalar dependencias y ejecutar:

        pip install -r requirements.txt

        python manage.py migrate

        python manage.py runserver

4. Usuarios de prueba

    Los nombres de usuario son:
        -admin
        -bodega
        -cliente1
        -cliente2
    Todos tienen de contraseña Inacap.2026

5. Rutas de la API

| Método    | Ruta                  | Token | Descripción               |
|
| GET       | `/api/categorias/`    | No    | Listar categorías         |
| GET       | `/api/juegos/`        | No    | Listar juegos             |
| GET       | `/api/juegos/<id>/`   | No    | Detalle de juego          |
| POST      | `/api/token/`         | No    | Obtener tokens JWT        |
| POST      | `/api/token/refresh/` | No    | Renovar token             |
| GET       | `/api/pedidos/`       | Sí    | Listar pedidos propios    |
| POST      | `/api/pedidos/`       | Sí    | Registrar pedido          |
| GET       | `/api/pedidos/<id>/`  | Sí    | Consultar pedido propio   |
| PATCH     | `/api/juegos/<id>/`   | Sí    | Modificar juego           |
| DELETE    | `/api/juegos/<id>/`   | Sí    | Método no permitido       |

    Ejemplos de peticiones(Se uso Thunder Client para las pruebas): 

        Consultar juegos:

            curl https://tienda-juegos-wtzl.onrender.com/api/juegos/
        
        Obtener token:

            curl -X POST https://tienda-juegos-wtzl.onrender.com/api/token/ \
            -H "Content-Type: application/json" \
            -d "{\"username\":\"cliente1\",\"password\":\"Inacap.2026\"}"
        

        Consultar pedidos:

            curl https://tienda-juegos-wtzl.onrender.com/api/pedidos/ \
            -H "Authorization: Bearer TOKEN_ACCESS"
        

        Registrar pedido:

        
            curl -X POST https://tienda-juegos-wtzl.onrender.com/api/pedidos/ \
            -H "Authorization: Bearer TOKEN_ACCESS" \
            -H "Content-Type: application/json" \
            -d "{\"juego\":1,\"nombre_cliente\":\"Cliente\",\"correo\":\"cliente@example.com\",\"telefono\":\"912345678\",\"cantidad\":2}"
            