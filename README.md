# 🔮 Enoch Oracle — Motor do Oráculo

> Motor **gratuito, determinístico e sem API paga** que calcula, a partir de nome + data/hora/local de nascimento, os resultados de um arsenal completo de sistemas de autoconhecimento — em Python, só com a biblioteca padrão.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)
![Dependências](https://img.shields.io/badge/depend%C3%AAncias-s%C3%B3%20stdlib-blueviolet?style=flat-square)
![Testes](https://img.shields.io/badge/testes-71%20passing-brightgreen?style=flat-square)
![Sistemas](https://img.shields.io/badge/sistemas-25%20plugins%20%2B%203%20question%C3%A1rios-gold?style=flat-square)
![Custo](https://img.shields.io/badge/custo-gratuito-brightgreen?style=flat-square)

> **Aviso importante:** as interpretações são **simbólicas, para reflexão**. Não são facto científico e **não preveem emprego, saúde ou destino**.
>
> O mapa numerológico em PDF do Sérgio usa a data **25/05/1994**, mas ele informou o nascimento em **25/06/1994 03:10, São Paulo**. Este projeto usa **25/06/1994** como exemplo e **não** assume que a data do PDF está certa — se a data do PDF estiver errada, os números dele mudam.

> **English summary:** Free, deterministic, dependency-free Python engine that computes self-knowledge results (Western/Vedic/Egyptian/Hellenistic/Arabic astrology, Pythagorean/Kabbalistic/Gematria/Tantric numerology, Human Design, Gene Keys, BaZi, Nine Star Ki, I Ching, Tarot, Runes, Mayan Tzolkin, Celtic/Druid, Tree of Life, Chakras, Tibetan astrology, palmistry as not-calculable, plus Enneagram/MBTI/Big Five as self-report questionnaires) from name + birth date/time/place. No paid APIs, no LLM calls in the core. Interpretations are symbolic reflection, not scientific fact. **Tests:** 71 passing.

---

## 📖 Índice

- [O que ele faz](#-o-que-ele-faz)
- [Para quem serve](#-para-quem-serve)
- [O arsenal completo](#-o-arsenal-completo)
- [Exemplo — Sérgio Henrique da Silva](#-exemplo--sérgio-henrique-da-silva-25061994-0310-são-paulo)
- [Como funciona](#-como-funciona)
- [Arquitetura](#-arquitetura)
- [Instalação](#-instalação)
- [Como usar](#-como-usar)
- [O que é exato e o que é aproximado](#-o-que-é-exato-e-o-que-é-aproximado)
- [Adicionar um novo sistema em 5 passos](#-adicionar-um-novo-sistema-em-5-passos)
- [Limitações conhecidas](#-limitações-conhecidas)
- [v0.3.0 — o que mudou](#-v030--o-que-mudou)
- [Próximos passos](#-próximos-passos)

---

## ✨ O que ele faz

Uma só chamada — `calcular_tudo(pessoa)` — devolve **um JSON com os 25 sistemas** calculados a partir dos mesmos dados de nascimento. Cada resultado traz os seus metadados: nome, versão, precisão (`exato` / `aproximado` / `não calculável`), fontes e se precisa da hora exata.

| Princípio | O que significa na prática |
| --- | --- |
| 🧮 **Determinístico** | Os mesmos dados de entrada dão sempre os mesmos resultados. Nada de aleatório escondido. |
| 💸 **Gratuito** | Só biblioteca padrão em execução. Nenhuma API paga, nenhuma chave. |
| 🧩 **Plugável** | Cada sistema é um plugin com a mesma interface. Adicionar um sistema novo não mexe no core. |
| 🚫 **Sem invenção** | Sem hora exata, os sistemas que precisam dela devolvem um **erro claro** — nunca um resultado inventado. |
| 🪞 **Interpretação separada** | O cálculo devolve números e símbolos. A interpretação vem depois, em templates, marcada como reflexão simbólica. O LLM é só um adaptador opcional, fora do core, e nunca é chamado automaticamente. |

## 🎯 Para quem serve

- **Para quem gosta de autoconhecimento:** calcula o seu mapa em vários sistemas de uma só vez, sem pagar por cada consulta.
- **Para quem está a aprender a programar:** um exemplo de arquitetura limpa — plugins, registo, separação entre cálculo e interpretação — com testes para cada sistema.
- **Para portfólio de Forward Deployed Engineer / AI Engineer:** demonstra design de motor extensível, efeméride própria, testes com *golden file* e documentação honesta sobre o que é exato e o que é aproximado.

## 🗂️ O arsenal completo

| # | Sistema | Precisão | O que calcula |
|---|---------|----------|---------------|
| 1 | Astrologia Ocidental | aproximado | Sol, Lua, planetas, Ascendente, MC, casas Placidus (aprox.), aspectos |
| 2 | Astrologia Cármica | aproximado | Nodo Norte (Rahu) / Nodo Sul (Ketu) |
| 3 | Astrologia Indiana / Védica | aproximado | Zodíaco sideral, Nakshatra da Lua, Dasha Vimshottari |
| 4 | Astrologia Egípcia | aproximado | Signo egípcio por data + decano solar |
| 5 | Numerologia Pitagórica | exato | Expressão, Motivação, Impressão, Destino, Missão |
| 6 | Numerologia Cabalística (NCT) | exato | Idem, tabela NCT brasileira + Triângulo da Vida / pirâmide |
| 7 | Numerologia Judaica / Gematria | aproximado | Valor hebraico por transliteração latina |
| 8 | Numerologia Tântrica | exato | Alma, Carma, Dom, Destino, Caminho |
| 9 | Desenho Humano | aproximado | Tipo, Perfil, Estratégia, Portões, Centros |
| 10 | Gene Keys | aproximado | Obra da Vida, Evolução, Radiância, Propósito |
| 11 | BaZi — Quatro Pilares (Chinês) | exato | Ano, Mês, Dia, Hora + zodíaco chinês completo (animal + elemento) |
| 12 | Feng Shui — Número Kua | exato | Kua + elemento |
| 13 | Nine Star Ki (Japonês) | exato | Estrela do ano (Honmei) e do mês (Getsumei) + zodíaco do ano |
| 14 | I Ching | aproximado | Hexagrama do portão do Sol + sorteio determinístico por data |
| 15 | Tarot — Arcanos Maiores | exato | Carta de nascimento (soma da data) |
| 16 | Runas — Futhark Antigo | exato | Runa pela data e pelo nome |
| 17 | Astrologia Maia — Tzolkin | aproximado | Kin, tom e selo solar |
| 18 | Astrologia Celta — Árvores | exato | Árvore + Ogham |
| 19 | Astrologia Druida (básica) | aproximado | Árvore + Ogham (tradição variável) |
| 20 | Astrologia Árabe | aproximado | Parte da Fortuna / do Espírito |
| 21 | Astrologia Helenística | aproximado | Casas de signo inteiro, seita diurna/noturna |
| 22 | Árvore da Vida / Cabala | aproximado | Sephira pelo Destino (10 Sephirot) |
| 23 | Chakras e elementos | aproximado | Chakra de foco simbólico |
| 24 | Astrologia Tibetana (básica) | aproximado | Animal do ano, Mewa, Parkha |
| 25 | Quirologia | **não calculável** | Precisa da mão — devolve estado explícito, não inventa |
| — | Eneagrama, MBTI, Big Five | autorrelato | Questionários (não são cálculo por data) — ver `questionarios.py` |

## 🌟 Exemplo — Sérgio Henrique da Silva, 25/06/1994 03:10, São Paulo

```bash
python -m autoconhecimento_fde --exemplo
python -m autoconhecimento_fde --exemplo --json > exemplos/saida_sergio.json
```

Resultados-chave verificados (ver `exemplos/golden_sergio.json`):

- Cabalística (nome de nascimento): Expressão **7**, Motivação **6**, Impressão **1**, Destino **9**, Missão **7**, ápice da pirâmide **5**
- Cabalística (nome social Sérgio Hásher): Expressão **6**, Motivação **1**, Impressão **5**, Destino **9**, Missão **6**, ápice **8**, sem triplas
- Ocidental: Sol **Câncer 3,55°**, Ascendente **Touro**, MC **Aquário**, Lua **Capricórnio**
- Védica: Sol sideral **Gêmeos**, Lua em **Uttara Ashadha**, Dasha inicial **Sol**
- BaZi: **Jia Xu / Geng Wu / Ren Wu / Ren Yin** — Cão de Madeira, Mestre do Dia Ren (Água)
- Nine Star Ki: **6 Metal Branco** (ano), **1 Água Branca** (mês)
- Desenho Humano (calculado, aproximado): **Projector**, perfil **6/5**, Sol portão **15.6**
  - Nota: o Sérgio diz ser Projetor **6/2**. O tipo coincide; o perfil calculado (6/5) difere do afirmado (6/2) — provavelmente por efeméride aproximada e pela data do Design (nascimento −88 dias). O motor trava o valor calculado e documenta a divergência, em vez de copiar a afirmação.
- Maia: Kin **166** (10 Cimi); Celta: **Carvalho** (Duir); Tarot: **IX — O Eremita**; Kua: **6 Metal**

## 🔄 Como funciona

```mermaid
flowchart TD
    P[Dados de nascimento<br/>nome, data, hora, timezone, lat/lon, cidade] --> V[Validação<br/>Pessoa normalizada]
    V --> C[core.py — calcular_tudo]
    C --> PL[Plugins — 25 sistemas<br/>cada um: calcular + metadados]
    C --> EF[efemeride.py<br/>ProvedorAproximado · stdlib + cache<br/>ProvedorSwissEphemeris · opcional]
    PL --> J[Um só JSON<br/>todos os sistemas + avisos]
    J --> I[interpretacao.py — SEPARADA<br/>textos simbólicos, nunca no cálculo]
    I --> OUT[CLI · API HTTP · Python]
```

## 🏛️ Arquitetura

```
Pessoa (nome, data, hora, timezone, lat/lon, cidade/país)
        │
        ▼
┌──────────────────────────── core.py ────────────────────────────┐
│  Plugin {nome, versão, precisão, fontes, requer_hora_exata}     │
│  REGISTRO de plugins  ·  calcular_tudo(pessoa) -> JSON           │
│  (se faltar hora exata: erro claro, nunca resultado inventado)   │
└──────────────┬──────────────────────┬──────────────────────────┘
               │                      │
   ┌───────────▼───────────┐  ┌───────▼────────────────┐
   │  Plugins (sistemas)   │  │  efemeride.py          │
   │  numerologia.py       │  │  ProvedorEfemeride     │
   │  astrologia.py        │  │  ├─ ProvedorAproximado │
   │  desenho_humano.py    │  │  │   (stdlib + cache)  │
   │  chines.py, japones.py│  │  └─ ProvedorSwiss      │
   │  sistemas_extra.py    │  │      (pyswisseph,      │
   │  questionarios.py     │  │       opcional)        │
   │  quirologia.py        │  └────────────────────────┘
   └───────────┬───────────┘
               │
   ┌───────────▼───────────────────────────────┐
   │  interpretacao.py (SEPARADA do cálculo)   │
   │  templates simbólicos + dados/            │
   │  interpretacoes.json · adaptador LLM      │
   │  opcional por variável de ambiente        │
   │  (nunca chamado pelo core)                │
   └───────────────────────────────────────────┘
               │
   ┌───────────▼───────────────────────────────┐
   │  Interfaces: CLI · API HTTP · calcular_tudo() │
   └───────────────────────────────────────────┘
```

## 📦 Instalação

**Pré-requisitos:** Python **3.10 ou superior**. Não há dependências de execução — só a biblioteca padrão. Para os testes, é preciso o `pytest`.

```bash
# 1. Clonar o repositório
git clone https://github.com/akamitatrush/enoch-oracle.git
cd enoch-oracle

# 2. Criar e ativar o ambiente virtual
python3 -m venv .venv
source .venv/bin/activate   # no Windows: .venv\Scripts\activate

# 3. Instalar a dependência de testes
pip install -r requirements.txt   # só pytest

# 4. Confirmar que está tudo a funcionar
python -m pytest   # 71 passed
```

## 🚀 Como usar

### Exemplo rápido (dados do Sérgio)

```bash
python -m autoconhecimento_fde --exemplo
python -m autoconhecimento_fde --exemplo --json > exemplos/saida_sergio.json
```

### Calcular para outra pessoa

```bash
python -m autoconhecimento_fde --nome "Maria Silva" --nascimento 1990-05-10 \
    --hora 08:30 --cidade "São Paulo" --lat -23.55 --lon -46.63 --tz America/Sao_Paulo
```

```bash
# Só um sistema (a opção --sistema pode repetir-se)
python -m autoconhecimento_fde --exemplo --sistema numerologia_cabalistica --sistema bazi

# Ver a lista de sistemas disponíveis
python -m autoconhecimento_fde --listar-sistemas
```

| Opção da CLI | Descrição |
| --- | --- |
| `--nome` | Nome completo da pessoa |
| `--nascimento` | Data de nascimento `AAAA-MM-DD` |
| `--hora` | Hora de nascimento `HH:MM` (opcional — mas sem ela, casas e Desenho Humano devolvem erro claro) |
| `--cidade`, `--pais` | Local de nascimento |
| `--lat`, `--lon` | Latitude / longitude (omissão: São Paulo) |
| `--tz` | Fuso horário IANA (ex.: `America/Sao_Paulo`) ou desvio em horas (ex.: `-3`) |
| `--sexo` | Usado pelo número Kua (omissão: `masculino`) |
| `--sistema` | Filtrar por chave do sistema (repetível) |
| `--exemplo` | Usa os dados de exemplo (Sérgio, 25/06/1994 03:10, São Paulo) |
| `--listar-sistemas` | Lista os plugins registados com precisão e fontes |
| `--json` | Devolve o resultado completo em JSON |

### Usar em Python

```python
from autoconhecimento_fde import Pessoa, calcular_tudo
from datetime import date, time

pessoa = Pessoa(nome="Sérgio Henrique da Silva", nascimento=date(1994, 6, 25),
                hora=time(3, 10), timezone="America/Sao_Paulo",
                latitude=-23.5505, longitude=-46.6333, cidade="São Paulo", pais="Brasil")
resultado = calcular_tudo(pessoa)  # um só JSON com todos os sistemas
# resultado = {"pessoa": {...}, "sistemas": {...}, "avisos": [...], "nota": ...}
```

### API HTTP mínima (só stdlib)

```bash
python -m autoconhecimento_fde.api   # http://127.0.0.1:8000
# GET /saude · GET /sistemas · POST /calcular
```

```bash
curl -X POST http://127.0.0.1:8000/calcular \
  -H 'Content-Type: application/json' \
  -d '{"nome":"Sérgio Henrique da Silva","nascimento":"1994-06-25","hora":"03:10","cidade":"São Paulo","lat":-23.5505,"lon":-46.6333,"tz":"America/Sao_Paulo"}'
```

| Endpoint | Método | Descrição |
| --- | --- | --- |
| `/saude` | `GET` | Saúde da API → `{"status": "ok"}` |
| `/sistemas` | `GET` | Lista de plugins registados |
| `/calcular` | `POST` | Corpo `{nome, nascimento, hora?, cidade?, lat?, lon?, tz?, sexo?}` → JSON completo |

## 🧪 Testes

```bash
python -m pytest
```

```text
71 passed
```

Os testes cobrem cada sistema e incluem um *golden file* (`exemplos/golden_sergio.json`): se algum cálculo mudar sem querer, o teste falha. Para regenerar o golden file depois de uma mudança intencional, ver `scripts/gerar_golden.py`.

## 🗂️ Estrutura de pastas

```text
enoch-oracle/
├── autoconhecimento_fde/
│   ├── __init__.py          # calcular_tudo, Pessoa
│   ├── core.py              # Plugin, REGISTRO, Pessoa, calcular_tudo()
│   ├── modelos.py           # Entrada (interno)
│   ├── util.py              # ângulos, dia juliano, tempo sideral
│   ├── efemeride.py         # ProvedorEfemeride + aproximação stdlib
│   ├── numerologia.py       # Pitagórica, NCT, Gematria, Tântrica
│   ├── astrologia.py        # Ocidental, Cármica, Védica, Egípcia, Helenística, Árabe
│   ├── desenho_humano.py   # Desenho Humano + Gene Keys
│   ├── chines.py            # BaZi + Kua
│   ├── japones.py           # Nine Star Ki
│   ├── sistemas_extra.py    # I Ching, Tarot, Runas, Maia, Celta, Druida, Cabala, Chakras, Tibetana
│   ├── questionarios.py     # Eneagrama, MBTI, Big Five (autorrelato)
│   ├── quirologia.py        # não calculável por data (estado explícito)
│   ├── interpretacao.py     # textos simbólicos, separados do cálculo
│   ├── motor.py             # regista todos os plugins
│   ├── cli.py / __main__.py # CLI
│   ├── api.py               # API HTTP mínima
│   └── dados/interpretacoes.json
├── tests/                   # testes por sistema + golden file (71 testes)
├── exemplos/golden_sergio.json
├── scripts/gerar_golden.py
├── requirements.txt         # só pytest
└── pyproject.toml
```

## ⚖️ O que é exato e o que é aproximado

- **Exato:** numerologias (Pitagórica, NCT, Tântrica), BaZi (dia por âncora verificada), Kua, Nine Star Ki, Tarot (soma da data), Runas, Celta.
- **Aproximado:** toda a astrologia (efeméride de baixa precisão JPL, Sol ~0,01°, Lua ~0,3°, planetas ~0,1–1°), casas Placidus (divisão em ascensão reta), Desenho Humano (Design = nascimento −88 dias), Védica (Ayanamsa Lahiri aproximado), Maia (âncora Dreamspell), I Ching por data, Tibetana básica.
- **Não calculável por data:** Quirologia (precisa da mão).
- **Autorrelato, não cálculo:** Eneagrama, MBTI e Big Five.

Para precisão profissional de astrologia, troque o provedor por `ProvedorSwissEphemeris` (biblioteca livre `pyswisseph`, opcional) — ver `efemeride.py`. Desde a v0.3.0 o provedor usa mesmo a biblioteca (`swisseph.calc_ut`); antes, devolvia silenciosamente a aproximação. O cálculo nunca depende de rede.

## ➕ Adicionar um novo sistema em 5 passos

1. Crie `autoconhecimento_fde/meu_sistema.py` com uma função `calcular(entrada) -> dict` — só matemática/tabelas, sem rede, sem LLM.
2. Declare os metadados: nome, versão, precisão (`exato`/`aproximado`), fontes e se requer hora exata.
3. Registe-o em `motor.py` com `registrar(Plugin(...))`.
4. Acrescente testes em `tests/test_meu_sistema.py` (valores verificados à mão).
5. Documente-o no README (tabela do arsenal) e no `exemplos/golden_sergio.json` se ele alterar o exemplo. Depois: `python -m pytest`.

## ⚠️ Limitações conhecidas

- A efeméride aproximada pode mudar uma linha de portão do Desenho Humano ou um grau de casa perto de uma fronteira — por isso o perfil calculado (6/5) pode diferir de calculadores profissionais (o Sérgio diz ser 6/2).
- As casas Placidus usam divisão em ascensão reta (aproximação documentada em `efemeride.py`); as casas de signo inteiro estão no sistema helenístico.
- A astrologia egípcia por data é uma tabela popular moderna, não o sistema histórico do Egito Antigo (que usava decanos).
- O MBTI/Eneagrama/Big Five aqui são versões curtas de autorrelato, não os instrumentos oficiais.
- As interpretações são simbólicas e servem para reflexão — não substituem aconselhamento profissional de saúde, carreira ou finanças.

## 🆕 v0.3.0 — o que mudou

Revisão completa do código (2026-12-07). **Bugs corrigidos — todos confirmados antes da correção:**

- **MBTI:** a pontuação usava blocos de 5 respostas consecutivas, mas os itens são intercalados por dimensão (uma ronda de 4 itens). Resultado: S/N alto devolvia ESTJ em vez de ENTJ. Agora usa o passo certo por dimensão (`questionarios.py`, testes em `tests/test_v030.py`).
- **Kua:** homens nascidos em anos cuja soma dos dígitos é 1 (1900, 2008, 2017…) quebravam com `KeyError: 10` — 11 − 1 = 10 não é um número Kua. Agora reduz-se a 1. E `sexo="mulher"` caía no ramo masculino (o código só testava se começava por "f"); agora "mulher"/"female"/"f" normalizam para "feminino".
- **Desenho Humano:** a lista de canais tinha só 34 únicos em vez dos 36 clássicos — faltavam (10, 57) e (20, 34). Sem o 20–34, um Manifesting Generator cujo Sacral só se ligava à Garganta por esse canal saía classificado errado. Também havia o mesmo canal duas vezes ((35, 36) e (64, 47)/(47, 64)).
- **Cabalística / Runas:** nome só com "X" (letra excluída da tabela NCT) quebrava o Triângulo da Vida com `IndexError`; nome só com dígitos devolvia Expressão 0 (fora da escala 1–9). Agora o nome precisa de ao menos uma letra (erro claro na `Pessoa`) e a cabalística devolve estado explícito quando não há pirâmide.
- **Provedor Swiss Ephemeris:** `ProvedorSwissEphemeris.posicoes()` fingia delegar à biblioteca mas devolvia a aproximação stdlib. Agora calcula mesmo com `swisseph.calc_ut` (Sol 93,47° vs 93,55° da aproximação, no exemplo — diferença < 0,1°).
- **CLI:** data/hora inválidas davam traceback; `--sistema` desconhecido devolvia um resultado vazio em silêncio. Agora ambos dão erro legível (código 2) e a saída truncada avisa para usar `--json`.
- **API:** `Content-Length` inválido derrubava a ligação sem resposta. Agora devolve 400 (ou 413 acima de 1 MB).
- **Outros:** `Pessoa` rejeita fuso horário IANA inválido com mensagem clara (antes era `ZoneInfoNotFoundError` no meio do cálculo); limpeza de imports e variáveis mortas.

**Sem mudanças que quebram nada:** a API pública, a CLI e o formato do JSON mantêm-se; o *golden file* do exemplo não mudou (os valores do Sérgio são os mesmos).

## 🔮 Próximos passos (ideias)

- **Novos sistemas calculáveis:** Zi Wei Dou Shu (Estrela Púrpura), Geomancia, astrologia coreana (Saju), numerologia caldeia, Ogham, Lenormand e calendário asteca/mexica (Tonalpohualli).
- **Questionários:** DISC e CliftonStrengths como módulos de autorrelato, no mesmo formato de `questionarios.py`.
- **Precisão:** `pyswisseph` como provedor padrão quando instalada, mantendo o aproximado como fallback sem rede (o adaptador já funciona desde a v0.3.0).
- **Interface web:** uma página simples por cima da API, com o resultado de todos os sistemas num só ecrã.
- **Exportar:** gerar um relatório em Markdown/PDF com o mapa completo de uma pessoa.
