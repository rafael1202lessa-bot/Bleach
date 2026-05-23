import streamlit as st
import joblib
import numpy as np

# 1. Configurar o título e o ícone do seu site
st.set_page_config(page_title="Bleach Resonance IA", page_icon="⚔️")
st.title("⚔️ Simulador de Batalhas - Bleach Resonance")
st.write("Esta IA foi treinada por você para prever chances de vitória!")

# 2. Carregar o cérebro da IA (ou criar um na hora se não achar o arquivo)
try:
    modelo = joblib.load('ia_bleach.pkl')
except:
    # Se o arquivo não existir, o site cria e treina a IA na hora!
    from sklearn.linear_model import LinearRegression
    
    dados_batalhas = np.array([[1000, 5000], [3000, 5000], [5000, 5000], [7000, 5000], [9000, 5000]])
    chances_vitoria = np.array([10, 30, 50, 75, 95])
    
    modelo = LinearRegression()
    modelo.fit(dados_batalhas, chances_vitoria)
    # Salva para as próximas vezes
    joblib.dump(modelo, 'ia_bleach.pkl')

# 3. Criar os campos para digitar os números no site
seu_poder = st.number_input("Digite o poder do seu Personagem:", min_value=0, value=5000)
poder_chefe = st.number_input("Digite o poder do Chefe:", min_value=0, value=5000)

# 4. Botão que faz a IA rodar e calcular
if st.button("Simular Batalha com IA"):
    # Organiza os dados digitados
    dados_usuario = np.array([[seu_poder, poder_chefe]])
    
    # A IA faz a previsão baseada no que aprendeu no Colab
    resultado = modelo.predict(dados_usuario)[0]
    
    # Garante que a porcentagem fique entre 0% e 100%
    resultado_final = max(0, min(100, resultado))
    
    # Mostra o resultado final na tela do site
    st.subheader(f"Resultado da IA:")
    st.write(f"Você tem **{resultado_final:.1f}%** de chance de vencer esta batalha.")
    
    # Mensagens personalizadas baseadas no resultado da IA
    if resultado_final > 70:
        st.success("🔥 Vitória muito provável! Vai fundo!")
    elif resultado_final > 40:
        st.warning("⚠️ Luta equilibrada. Treine o seu Parry!")
    else:
        st.error("💀 Chance de derrota alta. Melhore as suas armas antes!")
      
