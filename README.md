# Classificação de Tweets sobre Desastres com NLP

[![Status: Concluído](https://img.shields.io/badge/Status-Conclu%C3%ADdo-green?style=for-the-badge)](https://www.kaggle.com/competitions/nlp-getting-started)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)[![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)[![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)[![spaCy](https://img.shields.io/badge/spaCy-09A3D5?style=for-the-badge&logo=spacy&logoColor=white)](https://spacy.io/)
---

## 🎯 Objetivo do Projeto

O objetivo deste projeto é desenvolver um modelo de Processamento de Linguagem Natural (NLP) capaz de classificar tweets, determinando se um tweet específico se refere a um desastre real ou não. A principal dificuldade reside na ambiguidade da linguagem: palavras como "fogo" ou "explosão" podem ser usadas tanto em contextos literais (um incêndio) quanto figurativos (uma música "explosiva").

Este repositório documenta um processo iterativo e aprofundado de análise, engenharia de atributos, pré-processamento avançado e modelagem para alcançar alta precisão na tarefa.

---

## 🚀 Destaques e Metodologia Aplicada

Este projeto vai além de uma simples classificação de texto, explorando múltiplas abordagens para maximizar a performance do modelo.

1.  **Análise Exploratória Profunda (EDA):** Investigação detalhada da distribuição de classes (`target`) por `keyword`, identificando palavras-chave ambíguas, raras ou com forte viés, que se tornaram o foco principal para a melhoria do modelo.

2.  **Engenharia de Atributos Híbrida:**
    *   **Meta-Atributos:** Criação de mais de 20 características numéricas a partir dos metadados dos tweets (contagem de caracteres, palavras em maiúsculas, complexidade do texto, etc.).
    *   **Codificação por Alvo (Target Encoding):** As colunas `keyword` e `location` foram convertidas em features numéricas baseadas na probabilidade média de serem associadas a um desastre.
    *   **Contexto no Texto:** Uma técnica inovadora foi utilizada, onde os meta-atributos foram injetados diretamente no texto de entrada do modelo spaCy, fornecendo contexto adicional para a camada de NLU.

3.  **Pré-processamento Avançado de Texto:**
    *   **Corretor Ortográfico Contextual:** Desenvolvimento de um corretor ortográfico customizado que utiliza modelos de n-gramas (bigramas e trigramas) para sugerir correções baseadas no contexto da frase, superando corretores genéricos.
    *   **Segmentação de Palavras:** Implementação de uma lógica para segmentar palavras compostas, como `#californiawildfire` em `california wildfire`, usando um modelo probabilístico.

4.  **Aumento de Dados (Data Augmentation) com IA Generativa:**
    *   Utilização da API do Gemini para gerar novos exemplos de tweets sintéticos, focando especificamente nas `keywords` identificadas como problemáticas (raras ou ambíguas), para balancear o dataset e robustecer o treinamento.

5.  **Estratégia de Modelagem Múltipla:**
    *   **Modelo Baseado em Atributos:** Uma rede neural densa (Keras/TensorFlow) treinada exclusivamente com os meta-atributos numéricos.
    *   **Modelo Baseado em NLU:** Um classificador de texto (spaCy `textcat`) treinado com o texto limpo e enriquecido com os meta-atributos.
    *   **Modelo Híbrido (Ensemble):** Combinação das previsões dos dois modelos acima usando um meta-aprendiz (meta-learner) para obter um resultado final mais preciso e robusto.

6.  **Análise de Performance e Incerteza:**
    *   Análise aprofundada dos erros do modelo (Falsos Positivos e Falsos Negativos) para entender suas limitações.
    *   Quantificação da incerteza do modelo por `keyword`, correlacionando a confiança das previsões com a ambiguidade inerente aos dados.
    *   Ajuste fino do limiar de decisão (Threshold Tuning) para otimizar o F1-Score.

---

## 🏆 Principais Resultados

A abordagem iterativa permitiu um aumento significativo na performance:

-   **Marco 1:** Acurácia de **72%** utilizando apenas os atributos numéricos de meta-dados.
-   **Marco 2:** Acurácia de **80%** com um modelo NLU (spaCy) treinado com o texto e a `keyword` combinados.
-   **Marco 3 (Final):** Acurácia sólida de **83%** combinando o modelo NLU com os 4 meta-atributos mais importantes e ajustando o limiar de decisão para **0.46**, otimizando o F1-Score.

---

## 📂 Estrutura do Repositório

-   **/notebook:** Contém todos os Jupyter Notebooks com os experimentos.
    -   `ETL.ipynb`: Análise exploratória inicial dos dados.
    -   `TEste de correção.ipynb`: Desenvolvimento e teste do corretor ortográfico contextual e segmentador de palavras.
    -   `data_augmentation.ipynb`: Script para gerar dados sintéticos com a API do Gemini.
    -   `no_NLU.ipynb`: Treinamento do modelo baseado apenas em atributos numéricos.
    -   `only_nlu_qual_desastre.ipynb`: Treinamento do modelo NLU (spaCy) com texto enriquecido.
    -   `final.ipynb`: Versão consolidada do melhor modelo, incluindo pré-processamento, treinamento e avaliação.
-   **/data:** Contém os dados brutos, processados e de submissão.
-   **/models:** Pasta onde os modelos treinados são salvos.
-   `requirements.txt`: Lista de todas as dependências do projeto.

---

## ⚙️ Como Executar o Projeto

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/SEU-USUARIO/NLP_processamento_tweets_desastres.git
    cd NLP_processamento_tweets_desastres
    ```

2.  **Crie e ative um ambiente virtual:**
    ```bash
    # Windows
    python -m venv venv
    venv\Scripts\activate

    # macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Baixe os modelos de linguagem necessários:**
    ```bash
    python -m spacy download en_core_web_md
    python -m spacy download en_core_web_lg
    ```

5.  **Execute os Jupyter Notebooks:**
    Navegue até a pasta `notebook/` e abra os arquivos `.ipynb` para explorar as análises e modelos. O notebook `final.ipynb` contém a solução consolidada.

---

## 👨‍💻 Autor
Trabalho realizado por **Jonathas Martins da Rocha**.
Conecte-se comigo e explore mais projetos:

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/jonathas-rocha/)
[![Portfólio](https://img.shields.io/badge/Portf%C3%B3lio-000000?style=for-the-badge&logo=linkedin&logoColor=white)](https://jonathasmartinsdata.my.canva.site/)
