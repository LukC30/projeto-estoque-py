import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from gui.main_window_ui import Ui_MainWindow
from models.base import Base, engine, SessionLocal
from repository.produto_repo import (
    create_product,
    find_all_products,
    find_product_by_id,
    update_product,
    delete_product
)

Base.metadata.create_all(bind=engine)

class EstoqueApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.db = SessionLocal()

        # Conecta os botões às funções
        self.ui.createProduct.clicked.connect(self.adicionar_produto)
        self.ui.btnSearchAll.clicked.connect(self.listar_produtos)
        self.ui.btnDelete.clicked.connect(self.excluir_produto)
        self.ui.btnSearch.clicked.connect(self.listar_um_produto)
        self.ui.btnUpdate.clicked.connect(self.atualizar_produto)
        # Carrega produtos ao abrir
        self.listar_produtos()

    def adicionar_produto(self):
        nome = self.ui.inputNome.text()
        descricao = self.ui.inputDescricao.text()
        preco = float(self.ui.inputPreco.text())
        quantidade = int(self.ui.inputQuantidade.text())

        produto = create_product(self.db, nome, descricao, preco, quantidade)
        if produto:
            QMessageBox.information(self, "Sucesso", "Produto adicionado com sucesso!")
            self.listar_produtos()
        else:
            QMessageBox.warning(self, "Erro", "Erro ao adicionar produto.")

    def listar_produtos(self):
        self.ui.tableWidget.clearContents()
        self.ui.tableWidget.setRowCount(0)
        produtos = find_all_products(self.db)

        if not produtos:
            return

        for row_idx, p in enumerate(produtos):
            self.ui.tableWidget.insertRow(row_idx)
            self.ui.tableWidget.setItem(row_idx, 0, self._nova_celula(str(p.id)))
            self.ui.tableWidget.setItem(row_idx, 1, self._nova_celula(p.nome))
            self.ui.tableWidget.setItem(row_idx, 2, self._nova_celula(p.descricao))
            self.ui.tableWidget.setItem(row_idx, 3, self._nova_celula(f"{p.preco:.2f}"))
            self.ui.tableWidget.setItem(row_idx, 4, self._nova_celula(str(p.quantidade)))

    def listar_um_produto(self):
        item_id = int(self.ui.spinBox.text())
        if item_id <= 0:
            QMessageBox.warning(self, "Atenção", "O Id escolhido é 0")
            return
        
        item = find_product_by_id(self.db, item_id)

        if not item:
            QMessageBox.warning(self, "Atenção", "O Id escolhido não tem nenhum item")
            return
        self.ui.tableWidget.clear()
        self.ui.tableWidget.setItem(0, 0, self._nova_celula(str(item.id)))
        self.ui.tableWidget.setItem(0, 1, self._nova_celula(item.nome))
        self.ui.tableWidget.setItem(0, 2, self._nova_celula(item.descricao))
        self.ui.tableWidget.setItem(0, 3, self._nova_celula(f"{item.preco:.2f}"))
        self.ui.tableWidget.setItem(0, 4, self._nova_celula(str(item.quantidade)))

    def excluir_produto(self):
        item_id = int(self.ui.spinBox.text())
        if item_id <= 0:
            QMessageBox.warning(self, "Atenção", "Selecione um id para excluir.")
            return

        deleted = delete_product(self.db, item_id)
        if deleted:
            QMessageBox.information(self, "Sucesso", "Produto excluído!")
            self.listar_produtos()
        else:
            QMessageBox.warning(self, "Erro", "Erro ao excluir produto.")

    def atualizar_produto(self):
        item_id = int(self.ui.spinBox.text())
        if item_id <= 0:
            QMessageBox.warning(self, "Atenção", "O Id escolhido é 0")
            return
        nome = self.ui.inputNome.text()
        descricao = self.ui.inputDescricao.text()
        preco = float(self.ui.inputPreco.text())
        quantidade = int(self.ui.inputQuantidade.text())
        updated = update_product(self.db, item_id, nome, descricao, preco, quantidade)
        self.ui.tableWidget.clearContents()
        self.listar_produtos()

    def _nova_celula(self, texto):
        from PyQt5.QtWidgets import QTableWidgetItem
        return QTableWidgetItem(texto)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = EstoqueApp()
    window.show()
    sys.exit(app.exec_())
