# 🤘 Assistente Loja Du Rock

Agente de inteligência artificial que responde perguntas em linguagem natural com base nos documentos internos de uma loja online fictícia.

O projeto foi desenvolvido para o Challenge Final da formação, contemplando o processamento de documentos, a construção de um agente de IA e a preparação para implantação na Oracle Cloud Infrastructure (OCI).

## Sobre o projeto

A Loja Du Rock é um e-commerce fictício de camisetas, moletons, pôsteres, canecas, acessórios e itens colecionáveis relacionados ao universo do rock.

A empresa possui uma base de conhecimento com informações sobre:

- Política de privacidade;
- Política de reembolso e devoluções;
- Perguntas frequentes;
- Envios e entregas;
- Termos e condições.

O assistente permite que clientes e pessoas colaboradoras façam perguntas sem precisar pesquisar manualmente no documento.

## Funcionalidades

- Leitura e processamento de documento PDF;
- Divisão do conteúdo em trechos menores;
- Criação de embeddings;
- Busca semântica com banco vetorial;
- Respostas em linguagem natural;
- Indicação das páginas recuperadas;
- Tratamento de perguntas que não estão na base;
- Interface web simples com Streamlit.

## Arquitetura

O projeto utiliza uma arquitetura RAG — Retrieval-Augmented Generation.

```text
Documento PDF
      ↓
Extração do texto com PyPDF
      ↓
Divisão do conteúdo em trechos
      ↓
Criação de embeddings com Gemini
      ↓
Armazenamento e busca vetorial com FAISS
      ↓
Recuperação dos trechos relacionados à pergunta
      ↓
Envio do contexto para o Gemini
      ↓
Resposta em linguagem natural
```

O modelo recebe apenas os trechos recuperados do documento. As instruções do agente determinam que ele não deve inventar informações quando a resposta não estiver na base de conhecimento.

## Tecnologias utilizadas

- Python;
- Streamlit;
- LangChain;
- PyPDF;
- FAISS;
- Google Gemini;
- Python Dotenv;
- Git e GitHub;
- Oracle Cloud Infrastructure — implantação prevista.

## Estrutura do projeto

```text
loja-du-rock-assistente/
├── data/
│   └── base_conhecimento_loja_du_rock.pdf
├── docs/
│   ├── teste-informacao-ausente.png
│   └── teste-resposta-encontrada.png
├── tests/
│   └── perguntas_teste.md
├── .env.example
├── .gitignore
├── app.py
├── rag.py
├── README.md
└── requirements.txt
```

## Pré-requisitos

- Python instalado;
- Conta Google;
- Chave da API Gemini;
- Git, caso deseje clonar e versionar o projeto.

O projeto foi desenvolvido e testado localmente com Python 3.14.7.

## Como executar localmente

### 1. Clone o repositório

```bash
git clone https://github.com/tetsguitar/loja-du-rock-assistente.git
cd loja-du-rock-assistente
```

Substitua `URL_DO_REPOSITORIO` pelo endereço do projeto no GitHub.

### 2. Crie o ambiente virtual

No Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

No Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instale as dependências

```bash
python -m pip install -r requirements.txt
```

### 4. Configure a chave do Gemini

Copie o arquivo de exemplo:

```text
.env.example
```

Crie um arquivo chamado `.env` e adicione:

```env
GOOGLE_API_KEY=sua_chave_aqui
```

A chave verdadeira não deve ser publicada no GitHub.

### 5. Execute a aplicação

```bash
python -m streamlit run app.py
```

Acesse no navegador:

```text
http://localhost:8501
```

## Exemplos de perguntas

- Qual é o prazo para desistir de uma compra?
- O parcelamento no cartão é sem juros?
- O desconto do Pix pode ser combinado com cupom?
- Quando o frete é gratuito para o Nordeste?
- Posso trocar um produto personalizado?
- O que acontece depois de três tentativas de entrega?
- Quanto tempo leva um reembolso via Pix?
- Como posso solicitar a exclusão da minha conta?

## Exemplos de respostas

### Pergunta

```text
O parcelamento no cartão de crédito é sem juros?
```

### Resposta

```text
Sim, as compras com cartão de crédito podem ser parceladas em até
6 vezes sem juros, com uma parcela mínima de R$ 30.
```

### Pergunta fora da base

```text
Quais bandas tocarão no próximo Rock in Rio?
```

### Resposta

```text
Não encontrei essa informação na base de conhecimento da Loja Du Rock.
```

## Demonstração

### Resposta encontrada na base

![Resposta encontrada](docs/teste-resposta-encontrada.png)

### Tratamento de informação ausente

![Informação ausente](docs/teste-informacao-ausente.png)

## Testes

Os testes manuais estão documentados em:

```text
tests/perguntas_teste.md
```

Eles verificam:

- Respostas diretas;
- Regras com condições e exceções;
- Recuperação de páginas;
- Tratamento de informações ausentes;
- Prevenção de respostas inventadas.

## Segurança

- A chave da API é armazenada no arquivo `.env`;
- O `.env` não é enviado ao GitHub;
- A pasta `.venv` também é ignorada;
- O repositório contém somente o `.env.example`;
- A base de conhecimento utiliza dados fictícios;
- Nenhuma informação real de clientes é processada.

## Implantação na OCI

A implantação pública na Oracle Cloud Infrastructure será realizada após a validação local.

Esta seção será atualizada com:

- Serviço utilizado na OCI;
- Configuração da instância;
- Instruções de implantação;
- Variáveis de ambiente;
- Porta de acesso da aplicação;
- Link público;
- Captura de tela da aplicação em execução na nuvem.

**Status atual:** aplicação validada localmente; implantação na OCI pendente.

## Limitações

- O agente responde somente com base no documento fornecido;
- O funcionamento depende da disponibilidade da API Gemini;
- O nível gratuito possui limites de utilização;
- Os testes atuais são manuais;
- A aplicação ainda não possui autenticação;
- A implantação pública ainda será concluída.

## Melhorias futuras

- Suporte a vários documentos;
- Upload de documentos pela interface;
- Histórico de conversa;
- Testes automatizados;
- Autenticação de usuários;
- Painel administrativo;
- Atualização automática da base vetorial;
- Monitoramento da aplicação na nuvem.

## Autoria

Projeto desenvolvido por Maria Esther para o Challenge ONE - Alura.