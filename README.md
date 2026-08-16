# 🤘 Assistente Loja Du Rock

Agente de inteligência artificial que responde perguntas em linguagem natural com base nos documentos internos de uma loja online fictícia.

O projeto foi desenvolvido para o Challenge Final da formação ONE — Oracle Next Education, contemplando o processamento de documentos, a construção de um agente de IA com arquitetura RAG e sua implantação pública na Oracle Cloud Infrastructure (OCI).

## Aplicação publicada

Acesse a aplicação implantada na Oracle Cloud:

[🤘 Abrir o Assistente Loja Du Rock](http://164.152.34.118:8501)

> A aplicação utiliza uma instância gratuita da OCI. Caso o endereço esteja temporariamente indisponível, consulte as instruções de execução local deste README.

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
- Prevenção de respostas inventadas;
- Interface web com Streamlit;
- Execução pública na Oracle Cloud Infrastructure.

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
Envio do contexto recuperado para o Gemini
      ↓
Resposta em linguagem natural
      ↓
Interface web com Streamlit
      ↓
Publicação em uma instância OCI Compute
```

O modelo recebe os trechos recuperados do documento junto com a pergunta. As instruções do agente determinam que ele deve responder somente com base no contexto fornecido e informar quando a resposta não estiver presente na base de conhecimento.

## Tecnologias utilizadas

- Python;
- Streamlit;
- LangChain;
- PyPDF;
- FAISS;
- Google Gemini;
- Gemini Embeddings;
- Python Dotenv;
- Git e GitHub;
- Oracle Cloud Infrastructure;
- OCI Compute;
- Ubuntu Linux;
- systemd;
- iptables.

## Estrutura do projeto

```text
loja-du-rock-assistente/
├── data/
│   └── base_conhecimento_loja_du_rock.pdf
├── docs/
│   ├── demonstracao-oci.png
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

Para executar o projeto localmente:

- Python 3.11 ou superior;
- Conta Google;
- Chave da API Gemini;
- Git, caso deseje clonar o repositório.

O projeto foi testado:

- Localmente com Python 3.14.7;
- Na OCI com Python 3.11.16.

## Como executar localmente

### 1. Clone o repositório

```bash
git clone https://github.com/tetsguitar/loja-du-rock-assistente.git
cd loja-du-rock-assistente
```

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
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configure a chave do Gemini

Use o arquivo `.env.example` como referência e crie um arquivo chamado `.env` na raiz do projeto:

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

### Pergunta sobre parcelamento

```text
O parcelamento no cartão de crédito é sem juros?
```

Resposta:

```text
Sim, as compras com cartão de crédito podem ser parceladas em até
6 vezes sem juros, com uma parcela mínima de R$ 30.
```

### Pergunta sobre produto personalizado

```text
Posso trocar um produto personalizado?
```

Resposta:

```text
Produtos personalizados não são elegíveis para troca por preferência,
exceto em caso de defeito ou divergência.
```

### Pergunta fora da base

```text
Quais bandas tocarão no próximo Rock in Rio?
```

Resposta:

```text
Não encontrei essa informação na base de conhecimento da Loja Du Rock.
```

## Demonstração

### Aplicação executando na OCI

![Aplicação funcionando na OCI](docs/demonstracao-oci.png)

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

Também foram realizados testes na aplicação implantada na OCI para validar:

- Acesso pelo endereço público;
- Carregamento da interface;
- Processamento do documento;
- Comunicação com a API Gemini;
- Geração de respostas;
- Recuperação das páginas utilizadas;
- Execução independente do terminal SSH.

## Implantação na OCI

A aplicação foi implantada no serviço OCI Compute, na região Brazil East — São Paulo.

### Configuração utilizada

- Serviço: OCI Compute;
- Sistema operacional: Ubuntu Linux;
- Shape: `VM.Standard.E2.1.Micro`;
- Categoria: Always Free-eligible;
- Memória da instância: 1 GB;
- Memória swap configurada: 2 GB;
- Disco de inicialização: aproximadamente 46 GB;
- Python: 3.11.16;
- Porta SSH: `22`;
- Porta da aplicação: `8501`;
- Servidor da aplicação: Streamlit;
- Gerenciamento do processo: systemd.

### Rede

A infraestrutura de rede utiliza:

- Virtual Cloud Network: `loja-du-rock-vcn`;
- Subnet pública: `loja-du-rock-subnet`;
- Internet Gateway;
- Tabela de rotas com destino `0.0.0.0/0`;
- IP público atribuído à instância;
- Regra de entrada TCP para a porta `8501`;
- Regra de entrada TCP para a porta `22`.

### Processo de implantação

O processo de implantação foi realizado com as seguintes etapas:

1. Criação da instância OCI Compute;
2. Configuração da rede virtual e da subnet pública;
3. Criação do Internet Gateway;
4. Configuração da tabela de rotas;
5. Liberação das portas necessárias;
6. Conexão à instância por SSH;
7. Configuração de memória swap;
8. Instalação do Git e das dependências do sistema;
9. Clone do repositório do GitHub;
10. Instalação do Python 3.11 com `uv`;
11. Criação do ambiente virtual;
12. Instalação das dependências do projeto;
13. Configuração segura da variável `GOOGLE_API_KEY`;
14. Execução e validação da aplicação;
15. Criação de um serviço systemd;
16. Configuração da aplicação para inicialização automática.

### Execução como serviço

Na OCI, a aplicação é executada por um serviço systemd chamado:

```text
loja-du-rock
```

Comandos úteis para administração:

```bash
sudo systemctl status loja-du-rock
sudo systemctl restart loja-du-rock
sudo systemctl stop loja-du-rock
sudo systemctl start loja-du-rock
```

## Segurança

- A chave da API é armazenada no arquivo `.env`;
- O arquivo `.env` não é enviado ao GitHub;
- O `.env` possui permissões restritas na instância;
- As pastas de ambientes virtuais são ignoradas pelo Git;
- O repositório contém somente o `.env.example`;
- A base de conhecimento utiliza dados fictícios;
- Nenhuma informação real de clientes é processada;
- A chave privada SSH não é armazenada no repositório;
- A aplicação responde somente com base no documento fornecido.

## Limitações

- O agente responde somente com base no documento disponibilizado;
- O funcionamento depende da disponibilidade da API Gemini;
- O nível gratuito do Gemini possui limites de utilização;
- A instância gratuita da OCI possui recursos reduzidos;
- A primeira consulta pode levar mais tempo para processar;
- Os testes atuais são predominantemente manuais;
- A aplicação ainda não possui autenticação;
- O endereço utiliza HTTP e acesso direto por IP;
- A instância gratuita pode ser interrompida ou recuperada pela OCI em situações previstas nos termos do serviço.

## Melhorias futuras

- Suporte a vários documentos;
- Upload de documentos pela interface;
- Histórico de conversa;
- Testes automatizados;
- Autenticação de usuários;
- Configuração de domínio próprio;
- Certificado HTTPS;
- Painel administrativo;
- Atualização automática da base vetorial;
- Persistência do índice vetorial;
- Monitoramento da aplicação;
- Restrição do acesso SSH a endereços autorizados.

## Badge de conclusão

![Badge do Challenge Final](docs/badge-rag-agente-ia.png)

## Autoria

Projeto desenvolvido por Maria Esther para o Challenge ONE — Oracle Next Education e Alura.