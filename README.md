<div align="center">

# Pro-Producao

### Dashboard interativo de indicadores de produção industrial

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.68-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Pandas](https://img.shields.io/badge/Pandas-3.0-E7001C?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Plotly](https://img.shields.io/badge/Plotly-7.2-3F4F75?logo=plotly&logoColor=white)](https://plotly.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

![Demo](assets/demo.png)

</div>

---

## Sobre o projeto

Dashboard web construído em **Python + Streamlit** para monitoramento de indicadores de produção industrial. Os dados são **fictícios** e servem para fins de portfólio técnico — reproduzindo a mesma lógica de análise que uso profissionalmente na área de produção.

O painel permite filtrar por **período**, **turno** e **linha de produção**, exibindo em tempo real:

- **KPIs**: produção total, paradas, eficiência média e registros
- **Gráfico de linha**: volume produzido ao longo do tempo
- **Gráfico de barras**: paradas por motivo (manutenção, falta de insumo, etc.)
- **Tabela detalhada**: todos os registros filtrados

## Demonstração

<div align="center">

![Filtros e KPIs](assets/demo.png)
*Filtros laterais e cards de indicadores*

![Gráficos e tabela](assets/demo-graficos.png)
*Gráficos de produção, paradas e registros detalhados*

</div>

## Como rodar

```bash
# 1. Clonar o repositório
git clone https://github.com/Zarth12/dashboard-pro-producao.git
cd dashboard-pro-producao

# 2. Criar ambiente virtual (recomendado)
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Executar
streamlit run src/app.py
```

O dashboard abrirá automaticamente em `http://localhost:8501`.

## Estrutura do projeto

```
dashboard-pro-producao/
├── src/
│   ├── app.py              # Ponto de entrada (Streamlit)
│   └── config.py           # Design tokens e configurações
├── data/
│   └── producao_ficticia.csv  # Base de dados simulada (279 registros)
├── assets/                 # Screenshots e imagens
├── requirements.txt        # Dependências Python
├── .gitignore              # Ignorados pelo Git
└── README.md               # Este arquivo
```

## Tecnologias

| Tecnologia | Versão | Uso |
|-----------|--------|-----|
| Python | 3.11+ | Linguagem principal |
| Streamlit | 1.68 | Interface web interativa |
| Pandas | 3.0 | Manipulação de dados |
| Plotly | 7.2 | Gráficos interativos |
| statsmodels | 0.15 | Análise de tendências |
| openpyxl | 3.1 | Leitura de arquivos Excel |
| python-dotenv | 1.2 | Variáveis de ambiente |

## Funcionalidades

- Filtros interativos por período, turno e linha de produção
- 4 indicadores (KPIs) com status de meta/limite
- Gráfico de linha com área preenchida
- Gráfico de barras horizontais
- Tabela de dados com ordenação
- Tratamento de dados vazios com mensagem amigável
- Paleta industrial (Azul Profundo, Cinza Carbono, Laranja)
- Design responsivo (desktop e mobile)

## Possíveis melhorias

- Exportar relatório filtrado em PDF/Excel
- Comparação entre dois períodos (mês atual vs. anterior)
- Tendência com statsmodels (regressão linear)
- Alertas por e-mail quando eficiência cair abaixo do mínimo
- Deploy automático no Streamlit Community Cloud

## Licença

Distribuído sob a licença **MIT**. Veja [LICENSE](LICENSE) para mais detalhes.

## Autor

**Bruno Gabriel Schuster Zarth**

- GitHub: [@Zarth12](https://github.com/Zarth12)
- E-mail: z12zarth@gmail.com
- Localização: Horizontina - RS, Brasil

---

<div align="center">
Made with Python and Streamlit
</div>
