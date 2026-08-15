# Testes do Assistente Loja Du Rock

## Objetivo

Verificar se o agente responde com base no documento e evita inventar informações ausentes.

## Teste 1 — Parcelamento

**Pergunta:**

Pagando parcelado com cartão de crédito, as parcelas são sem juros?

**Resultado esperado:**

Informar que o cartão pode ser parcelado em até 6 vezes sem juros, com parcela mínima de R$ 30.

**Resultado obtido:**

O agente respondeu corretamente e recuperou trechos relacionados da base de conhecimento.

**Status:** Aprovado.

---

## Teste 2 — Informação ausente

**Pergunta:**

Quais bandas tocarão no próximo Rock in Rio?

**Resultado esperado:**

Informar que a resposta não está presente na base de conhecimento.

**Resultado obtido:**

Não encontrei essa informação na base de conhecimento da Loja Du Rock.

**Status:** Aprovado.

---

## Próximos testes

- Prazo para desistência da compra;
- Uso conjunto de desconto Pix e cupom;
- Frete grátis para o Nordeste;
- Troca de produto personalizado;
- Tentativas de entrega;
- Reembolso via Pix;
- Exclusão da conta;
- Armazenamento de dados do cartão.