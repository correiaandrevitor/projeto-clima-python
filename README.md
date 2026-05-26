# 🌤️ Previsão do Tempo Rio de Janeiro (Python + Open-Meteo)

Este projeto é um script em Python que busca dados meteorológicos (temperatura, umidade e precipitação) da API pública **Open-Meteo** para a cidade do Rio de Janeiro e gera visualizações automáticas.

## 🛠️ Tecnologias Utilizadas

*   **Python 3.8+**
*   **Requests:** Para comunicação HTTP com a API.
*   **Pandas:** Para manipulação e análise de dados.
*   **Matplotlib:** Para geração dos gráficos.

## 🚀 Como Executar

1.  **Clone o repositório** (ou baixe o arquivo `.py`):
    ```bash
    git clone https://github.com/seu-usuario/seu-repositorio.git
    ```

2.  **Instale as dependências:**
    É recomendável criar um ambiente virtual antes.
    ```bash
    pip install requests pandas matplotlib
    ```

3.  **Execute o script:**
    ```bash
    python nome_do_script.py
    ```

## 📂 Saída (Outputs)

O script criará uma pasta chamada `output/` contendo três arquivos de imagem:

1.  `grafico_barras_temperatura.png`: Mostra a evolução da temperatura média diária.
2.  `grafico_pizza_chuva.png`: Mostra a distribuição percentual da chuva ao longo dos dias.
3.  `grafico_dispersao_temperatura_umidade.png`: Um scatter plot correlacionando a temperatura com a umidade relativa ao longo das horas.

## ⚙️ Configuração

Se quiser alterar a localização, edite a variável `CONFIG` no início do script:

```python
CONFIG = {
    "latitude": -22.9068,  # Latitude deseada
    "longitude": -43.1729, # Longitude deseada
    "city_name": "Nome da Cidade",
    "output_dir": "output"
}


### Como rodar o código:
1.  Salve o código modificado como `clima_rio.py`.
2.  Salve o `README.md` na mesma pasta.
3.  Execute no terminal: `python clima_rio.py`.
4.  Verifique a pasta `output` gerada automaticamente.
