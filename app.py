import streamlit as st
import yagmail

# Função para formatar no estilo brasileiro
def formatar_reais(valor):
    return f"R$ {valor:,.2f}".replace(",", "v").replace(".", ",").replace("v", ".")

st.set_page_config(page_title="Metas de Barbeiros", layout="centered")
st.title("📋 Cadastro de Metas dos Barbeiros")

with st.form("formulario_metas"):
    nome = st.text_input("Nome do colaborador")
    email = st.text_input("E-mail")
    mes1 = st.number_input("Faturamento Mês 1 (R$)", min_value=0.0)
    mes2 = st.number_input("Faturamento Mês 2 (R$)", min_value=0.0)
    mes3 = st.number_input("Faturamento Mês 3 (R$)", min_value=0.0)
    nps_ok = st.checkbox("✅ Bateu a meta de NPS (sem reclamações)?")

    enviado = st.form_submit_button("📨 Calcular")

if enviado:
    # 1. Cálculos
    media = (mes1 + mes2 + mes3) / 3
    media_fmt = formatar_reais(media)
    meta_12 = formatar_reais(media * 0.12)
    meta_15 = formatar_reais(media * 0.15)
    meta_18 = formatar_reais(media * 0.18)

    # 2. Mensagem
    mensagem = f"""
Olá {nome}!

Com base no seu faturamento médio dos últimos 3 meses ({media_fmt}), sua meta de serviço extra para este mês é:

- 12% ({meta_12}) = R$100 de bônus
- 15% ({meta_15}) = R$150 de bônus
- 18% ({meta_18}) = R$200 de bônus

📦 Produtos:
- R$350 = +R$50
- R$600 = +R$30 adicionais
- R$900 = +R$30 adicionais
- +R$30 a cada R$300 extras

🗣️ Pós-venda (NPS):
- Sem reclamações = +R$100
{"✅ Você já garantiu esse bônus!" if nps_ok else ""}

Bons cortes e sucesso! ✂️
    """

    # 3. Exibe no navegador
    st.success("Meta calculada! Veja abaixo a mensagem gerada:")
    st.text_area("📨 Prévia da mensagem", value=mensagem, height=300)

    # 4. Envia o e-mail
    try:
        yag = yagmail.SMTP("barbeariaseuliah@gmail.com", "vwngpytlkzzvtgry")
        yag.send(to=email, subject="Suas metas do mês", contents=mensagem)
        st.success(f"E-mail enviado para {email} com sucesso! ✅")
    except Exception as e:
        st.error("❌ Erro ao enviar o e-mail.")
        st.code(str(e))
