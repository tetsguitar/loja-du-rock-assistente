import streamlit as st

from rag import criar_base_vetorial, responder_pergunta


st.set_page_config(
    page_title="Assistente Loja Du Rock",
    page_icon="🤘",
    layout="centered",
)


@st.cache_resource
def carregar_base():
    """
    Processa o PDF apenas uma vez enquanto a aplicação estiver aberta.
    """
    return criar_base_vetorial()


st.title("🤘 Assistente Loja Du Rock")

st.write(
    """
    Tire dúvidas sobre compras, pagamentos, privacidade,
    devoluções, trocas, reembolsos, envios e entregas.
    """
)

st.info(
    "As respostas são geradas com base nos documentos da Loja Du Rock."
)


with st.expander("Exemplos de perguntas"):
    st.markdown(
        """
        - Qual é o prazo para desistir de uma compra?
        - Posso usar o desconto do Pix junto com um cupom?
        - Quando o frete é gratuito para o Nordeste?
        - Posso trocar um produto personalizado?
        - O que acontece após três tentativas de entrega?
        """
    )


try:
    with st.spinner("Preparando a base de conhecimento..."):
        base_vetorial = carregar_base()

except Exception as erro:
    st.error(
        "Não foi possível processar a base de conhecimento."
    )
    st.exception(erro)
    st.stop()


pergunta = st.text_area(
    "Digite sua pergunta:",
    placeholder="Exemplo: Qual é o prazo para solicitar uma devolução?",
    height=100,
)


if st.button(
    "Perguntar",
    type="primary",
    use_container_width=True,
):
    if not pergunta.strip():
        st.warning("Digite uma pergunta antes de continuar.")

    else:
        try:
            with st.spinner("Consultando a Loja Du Rock..."):
                resultado = responder_pergunta(
                    pergunta,
                    base_vetorial,
                )

            st.subheader("Resposta")
            st.write(resultado["resposta"])

            paginas = ", ".join(
                str(pagina)
                for pagina in resultado["paginas"]
            )

            st.caption(
              f"Trechos recuperados das páginas: {paginas}."
          )

        except Exception as erro:
            st.error(
                "Não foi possível gerar a resposta."
            )
            st.exception(erro)


st.divider()

st.caption(
    "Projeto desenvolvido para o Challenge Final."
)