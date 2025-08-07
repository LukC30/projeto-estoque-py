# 🧮 Sistema de Gerenciamento de Estoque

Este é um projeto acadêmico desenvolvido em Python que tem como objetivo fornecer um sistema simples de gerenciamento de estoque com interface gráfica. A aplicação utiliza **PyQt5** para a interface, **SQLite** como banco de dados e **SQLAlchemy** como ORM para manipulação de dados de forma mais segura e organizada.

---

## 📁 Estrutura do Projeto

projeto-estoque-py/
├── db/
│ ├── estoque.db
│ └── reset_db.py
├── gui/
│ ├── main_window.ui
│ └── main_window_ui.py
├── models/
│ ├── base.py
│ └── produto.py
├── main.py
├── requirements.txt
└── README.md

---

## ⚙️ Funcionalidades

- Cadastro de produtos
- Listagem de produtos em estoque
- Atualização de informações
- Exclusão de produtos
- Interface amigável com PyQt5
- Banco de dados local (SQLite)

---

## 🚀 Como executar o projeto

### 1. Crie um ambiente virtual (opcional, mas recomendado)

```bash
python -m venv venv
venv\Scripts\activate    # Windows
# source venv/bin/activate  # Linux/macOS

2. Instale as dependências
pip install -r requirements.txt

3. (Opcional) Recrie o banco de dados
Se desejar resetar o banco (apagar todos os dados e recriar a estrutura):
python db/reset_db.py

4. Execute a aplicação
python main.py
🛠️ Gerar arquivo da interface com PyQt5
Se você modificar a interface gráfica (.ui) com o Qt Designer, converta novamente para .py com:

bash
Copiar
Editar
pyuic5 gui/main_window.ui -o gui/main_window_ui.py
📚 Tecnologias Utilizadas
Python 3.11+

PyQt5

Qt Designer

SQLite

SQLAlchemy

📌 Observações
O banco estoque.db é criado automaticamente caso não exista.

Estrutura organizada em camadas (modelo, interface, banco).

Projeto ideal para estudo de GUI, ORM e boas práticas de separação de responsabilidades.