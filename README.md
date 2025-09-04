# Testes Funcionais com Selenium (Python)

## Passos para rodar

1. Criar e ativar ambiente virtual (opcional mas recomendado):
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate # Linux/Mac
   ```

2. Instalar dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Rodar todos os testes:
   ```bash
   pytest -v
   ```

## Testes incluídos
- SauceDemo (login e carrinho)
- TheInternet (Herokuapp - login)
- PracticeTestAutomation (login sucesso/erro)
- OrangeHRM (login painel administrativo)
