import requests
import pandas as pd
import matplotlib.pyplot as plt
import os
from datetime import datetime

# Configurações da API e do Projeto
CONFIG = {
    "latitude": -22.9068,
    "longitude": -43.1729,
    "city_name": "Rio de Janeiro",
    "output_dir": "output"
}

def create_output_directory():
    """Verifica e cria o diretório de saída se não existir."""
    if not os.path.exists(CONFIG["output_dir"]):
        os.makedirs(CONFIG["output_dir"])
        print(f"Diretório '{CONFIG['output_dir']}' criado.")

def fetch_weather_data():
    """Busca dados meteorológicos da Open-Meteo API."""
    url = "https://api.open-meteo.com/v1/forecast"
    
    params = {
        "latitude": CONFIG["latitude"],
        "longitude": CONFIG["longitude"],
        "hourly": "temperature_2m,relative_humidity_2m,precipitation",
        "forecast_days": 7,
        "timeformat": "unixtime", # Formato padrão para facilitar parsing
        "timezone": "auto" # Detectar fuso horário local
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status() # Lança exceção para códigos 4xx/5xx
        return response.json()
    except requests.exceptions.HTTPError as e:
        print(f"Erro de HTTP: {e}")
        exit()
    except requests.exceptions.RequestException as e:
        print(f"Erro de conexão: {e}")
        exit()

def process_data(data_json):
    """Processa o JSON e retorna DataFrames diários e horários."""
    hourly_data = data_json["hourly"]
    
    # Criar DataFrame
    df = pd.DataFrame(hourly_data)
    
    # Converter tempo (unix timestamp) para datetime
    # Open-Meteo pode retornar segundos ou formato ISO string dependendo da config
    #Aqui assumimos que a API devolveu strings ISO ou我们将处理常见情况
    if "time" in df.columns:
         df["time"] = pd.to_datetime(df["time"])
    
    # Criar coluna de Data (apenas data, sem hora)
    df["date"] = df["time"].dt.date
    
    # Agregação Diária
    df_daily = df.groupby("date").agg({
        "temperature_2m": "mean",
        "relative_humidity_2m": "mean",
        "precipitation": "sum"
    }).reset_index()

    # Renomear colunas para clareza
    df_daily.columns = ["date", "temp_mean", "humidity_mean", "precipitation_sum"]
    
    return df, df_daily

def generate_plots(df_hourly, df_daily):
    """Gera e salva os gráficos."""
    
    # 1. Gráfico de Barras (Temperatura Média)
    plt.figure(figsize=(10, 6))
    plt.bar(df_daily["date"].astype(str), df_daily["temp_mean"], color='#FF6F61', edgecolor='black')
    plt.title(f"Temperatura Média Diária - {CONFIG['city_name']}", fontsize=14)
    plt.xlabel("Data", fontsize=12)
    plt.ylabel("Temperatura (°C)", fontsize=12)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{CONFIG['output_dir']}/grafico_barras_temperatura.png")
    plt.close()
    print("Gráfico de barras salvo.")

    # 2. Gráfico de Pizza (Distribuição da Chuva)
    plt.figure(figsize=(8, 8))
    # Filtrar apenas dias que choveu para o gráfico fazer sentido
    df_rain = df_daily[df_daily["precipitation_sum"] > 0]
    
    if not df_rain.empty:
        plt.pie(
            df_rain["precipitation_sum"], 
            labels=df_rain["date"].astype(str), 
            autopct="%1.1f%%", 
            startangle=140,
            colors=plt.cm.Blues(array(range(len(df_rain))) + 0.2) # Cores suaves
        )
        plt.title("Distribuição da Precipitação por Dia")
        plt.tight_layout()
        plt.savefig(f"{CONFIG['output_dir']}/grafico_pizza_chuva.png")
    else:
        print("Aviso: Sem precipitação registrada nos dias selecionados.")
    plt.close()

    # 3. Gráfico de Dispersão (Temp vs Umidade)
    plt.figure(figsize=(10, 6))
    scatter = plt.scatter(
        df_hourly["temperature_2m"], 
        df_hourly["relative_humidity_2m"], 
        c=df_hourly["time"].astype('int64'), # Colorir pelo tempo para mostrar evolução
        cmap='viridis', 
        alpha=0.6
    )
    plt.colorbar(scatter, label="Tempo")
    plt.title("Relação entre Temperatura e Umidade Relativa")
    plt.xlabel("Temperatura (°C)")
    plt.ylabel("Umidade Relativa (%))")
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig(f"{CONFIG['output_dir']}/grafico_dispersao_temperatura_umidade.png")
    plt.close()
    print("Gráfico de dispersão salvo.")

if __name__ == "__main__":
    print("-" * 30)
    print(f"Iniciando script para {CONFIG['city_name']}")
    print("-" * 30)

    create_output_directory()
    
    # 1. Busca
    raw_data = fetch_weather_data()
    print("Dados recebidos da API com sucesso!")
    
    # 2. Processamento
    df_hourly, df_daily = process_data(raw_data)
    print("\nDados Processados (Diários):")
    print(df_daily)
    
    # 3. Visualização
    generate_plots(df_hourly, df_daily)
    print("\nTodos os gráficos foram gerados na pasta 'output/'.")
