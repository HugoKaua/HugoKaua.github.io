# hugokaua.github.io

Meu portfólio e currículo, no ar em **[hugokaua.github.io](https://hugokaua.github.io)**, em português e [inglês](https://hugokaua.github.io/en/).

- HTML e CSS puros, sem biblioteca externa: abre rápido e funciona em redes que bloqueiam CDN
- Site e currículo (página e PDF) saem dos mesmos textos, então nunca se contradizem
- Todo o texto fica em [`tools/gerar.py`](tools/gerar.py)

## Como alterar

```bash
python3 tools/gerar.py          # gera as páginas
python3 tools/gerar.py --pdf    # gera também os PDFs do currículo (precisa do Playwright)
python3 -m http.server 8000     # abre em http://localhost:8000
```

Fonte [Archivo](https://github.com/Omnibus-Type/Archivo), licença OFL.
