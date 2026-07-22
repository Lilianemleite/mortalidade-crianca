# Hospital da Criança São Luis - Mortalidade Analysis

## Estrutura do Projeto

```
mortalidade-crianca/
├── mortality_analysis.py          # Script principal de análise
├── README.md                       # Documentação completa
├── .gitignore                      # Arquivos a ignorar no git
├── requirements.txt                # Dependências do projeto
│
├── data/                           # Pasta para dados (se usar)
│   └── Mortalidade Hospital...xlsx # Arquivo Excel (NÃO commitar)
│
└── output/                         # Pasta de saída (gerada)
    ├── 01_top_causes_comparison.png
    ├── 02_stacked_causes.png
    ├── 03_mortality_distribution.png
    ├── 04_trend_analysis.png
    ├── 05_age_groups_comparison.png
    └── 06_age_trends.png
```

## Próximos Passos

1. ✅ Script de análise criado
2. ✅ README criado
3. ✅ .gitignore criado
4. ⏳ Adicione o arquivo Excel ao repositório (ou configure seu local)
5. ⏳ Crie um arquivo `requirements.txt`:

```bash
pip freeze > requirements.txt
```

6. ⏳ Execute a análise:

```bash
python mortality_analysis.py
```

## Notas Importantes

- **Dados sensíveis:** O arquivo Excel NÃO será versionado (está em .gitignore)
- **Segurança:** Mantenha o repositório privado
- **Reprodutibilidade:** Use `requirements.txt` para garantir que todos usem as mesmas versões das bibliotecas

---

**Criado em:** 22 de Julho de 2026
