import psycopg2
import csv
import io

# Parâmetros de conexão com o banco de dados
db_params = {
    "host": "localhost",
    "database": "ampla",
    "user": "postgres",
    "password": "root",
    "port": "5432"
}

csv_file_path = "dados.csv"
table_name = "dados_brutos"

conn = None
cursor = None

try:
    # Estabelece a conexão com o banco de dados PostgreSQL
    conn = psycopg2.connect(**db_params)
    cursor = conn.cursor()
    cursor.execute("SET datestyle = 'MDY';") # Configura o formato de data para o PostgreSQL

    # Define a estrutura da tabela de destino
    colunas_da_tabela = [
        'invoiceno VARCHAR(50)',
        'stockcode VARCHAR(50)',
        'description TEXT',
        'quantity INTEGER',
        'invoicedate TIMESTAMP',
        'unitprice DECIMAL(10, 2)',
        'customerid VARCHAR(50)',
        'country VARCHAR(100)'
    ]
    
    # Cria a tabela no banco de dados, se ela não existir
    create_table_query = f"""
    CREATE TABLE IF NOT EXISTS {table_name} (
        {', '.join(colunas_da_tabela)}
    );
    """
    
    print(f"Criando a tabela '{table_name}'...")
    cursor.execute(create_table_query)
    conn.commit()
    print("Tabela criada com sucesso ou já existente.")

    nomes_das_colunas = [col.split()[0] for col in colunas_da_tabela]

    # Inicia o processo de ingestão de dados
    with open(csv_file_path, 'r', encoding='latin-1') as f:
        next(f) # Ignora a linha de cabeçalho do arquivo CSV
        cursor.copy_expert( 
            # Utiliza o comando COPY para uma ingestão eficiente de dados
            # As opções de formato tratam vírgulas internas nos campos de texto.            
            f"""
            COPY {table_name} ({', '.join(nomes_das_colunas)})
            FROM STDIN
            WITH (FORMAT csv, DELIMITER ',', QUOTE '"');
            """,
            f
        )

    conn.commit()
    print(f"Dados importados com sucesso para a tabela '{table_name}'.")

except (Exception, psycopg2.DatabaseError) as error:
    print("Erro durante a importação dos dados:", error)
    if conn:
        conn.rollback() # Reverte a transação em caso de erro

finally:
    if cursor:
        cursor.close()
    if conn:
        conn.close()