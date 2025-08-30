import pandas as pd
import os

def criar_subset_por_keywords(caminho_entrada, nome_saida, num_keywords=10):
    """
    Lê um arquivo CSV de treino, seleciona as N keywords mais comuns
    e salva um novo CSV contendo apenas as linhas com essas keywords.

    Args:
        caminho_entrada (str): O caminho para o arquivo 'train.csv'.
        nome_saida (str): O nome do arquivo de saída (ex: 'train_leve.csv').
        num_keywords (int): O número de keywords mais comuns a serem selecionadas.
    """
    print(f"Lendo o arquivo de entrada: {caminho_entrada}")
    
    # --- 1. Carregar o DataFrame ---
    try:
        df = pd.read_csv(caminho_entrada)
    except FileNotFoundError:
        print(f"ERRO: O arquivo '{caminho_entrada}' não foi encontrado. Verifique o caminho.")
        return

    # --- 2. Encontrar as N keywords mais comuns ---
    # value_counts() já conta e ordena, e ignora os NaNs por padrão.
    top_keywords = df['keyword'].value_counts().head(num_keywords).index.tolist()
    
    print(f"\nAs {num_keywords} keywords mais comuns encontradas são:")
    print(top_keywords)

    # --- 3. Filtrar o DataFrame original ---
    # .isin() é a forma mais eficiente de selecionar linhas com base em uma lista de valores.
    df_leve = df[df['keyword'].isin(top_keywords)]
    
    print(f"\nTotal de {len(df_leve)} linhas selecionadas.")

    # --- 4. Construir o caminho de saída e salvar o novo CSV ---
    # os.path.dirname() pega o diretório do arquivo de entrada.
    # os.path.join() junta o diretório e o nome do novo arquivo de forma segura.
    diretorio_saida = os.path.dirname(caminho_entrada)
    caminho_saida = os.path.join(diretorio_saida, nome_saida)
    
    # Salvar o DataFrame filtrado. index=False evita que o pandas salve uma coluna de índice extra.
    df_leve.to_csv(caminho_saida, index=False)
    
    print(f"\nArquivo '{nome_saida}' salvo com sucesso na pasta: {diretorio_saida}")


# --- PONTO DE EXECUÇÃO PRINCIPAL ---
if __name__ == "__main__":
    # --- Configure seus arquivos aqui ---
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Caminho para o seu arquivo de treino original.
    project_root = os.path.dirname(script_dir)

    # Altere este caminho se o seu arquivo estiver em outro lugar.
    caminho_train_original = os.path.join(project_root, 'data', 'row', 'train.csv')
    
    # Nome do novo arquivo que será criado.
    nome_train_leve = 'train_leve.csv'
    
    # Executar a função
    criar_subset_por_keywords(caminho_train_original, nome_train_leve, num_keywords=10)