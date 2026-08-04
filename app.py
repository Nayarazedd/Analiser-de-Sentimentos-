import streamlit as st
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from deep_translator import GoogleTranslator

# Inicializa o analisador de sentimentos direto, sem precisar baixar léxico do NLTK
sia = SentimentIntensityAnalyzer()

st.title("Análise de Sentimentos")
st.write("Digite um texto em português para descobrir o sentimento.")

# Recebe o texto do usuário
texto_usuario = st.text_area("Insira seu texto:")

# Botão para disparar a análise
if st.button("Analisar"):
    if texto_usuario:
        # Traduz o texto de PT para EN
        texto_en = GoogleTranslator(source='pt', target='en').translate(texto_usuario)
        
        # Calcula a pontuação de sentimento
        resultado = sia.polarity_scores(texto_en)
        score = resultado['compound']
        
        # Define o label com base na pontuação
        if score >= 0.05:
            label = "Positivo"
        elif score <= -0.05:
            label = "Negativo"
        else:
            label = "Neutro"
            
        # Mostra o resultado final
        st.write(f"**Sentimento:** {label}")
        st.write(f"**Score Compound:** {score}")
    else:
        st.warning("Por favor, digite um texto antes de analisar.")
