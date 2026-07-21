import tkinter as tk
from tkinter import filedialog, messagebox
import os
import platform
import subprocess
import pandas as pd
from pathlib import Path
import re

# Importar motor
from rename_files import executar_processo_renomeacao

def abrir_arquivo_por_sistema(caminho_arquivo):
    """
    Função utilitária para abrir arquivos automaticamente de forma 
    multiplataforma, identificando o Sistema Operacional vigente.
    """
    sistema = platform.system()
    caminho_str = str(caminho_arquivo)

    try:
        if sistema == "Windows":
            os.startfile(caminho_str)
        elif sistema == "Darwin":  # macOS
            subprocess.Popen(["open", caminho_str])
        else:  # Linux (Ubuntu, Mint, Fedora, Debian, etc.)
            subprocess.Popen(["xdg-open", caminho_str])
    except Exception as e:
        print(f"Não foi possível abrir o arquivo automaticamente no {sistema}: {e}")

class RenomeadorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Renomeador de Arquivos")
        self.root.geometry("500x250")

        tk.Label(root, text="Caminho da Pasta:", font=("Arial", 10, "bold")).pack(pady=10)
        
        self.frame_busca = tk.Frame(root)
        self.frame_busca.pack(padx=20, fill='x')

        self.entrada_caminho = tk.Entry(self.frame_busca)
        self.entrada_caminho.pack(side='left', expand=True, fill='x', padx=(0, 5))

        self.btn_buscar = tk.Button(self.frame_busca, text="Buscar", command=self.selecionar_pasta)
        self.btn_buscar.pack(side='right')

        self.btn_gerar = tk.Button(root, text="1. GERAR LISTA NO EXCEL", bg="#28a745", fg="white", 
                                   font=("Arial", 10, "bold"), command=self.gerar_excel)
        self.btn_gerar.pack(pady=20)

        self.btn_renomear = tk.Button(root, text="2. EXECUTAR RENOMEAÇÃO AGORA", bg="#007bff", fg="white", 
                                      font=("Arial", 10, "bold"), command=self.finalizar)
        
        # Crédito rodapé
        self.label_creditos = tk.Label(
            root, 
            text="Developed by LPM", 
            font=("Arial", 8, "italic"),
            fg="gray"                    
        )
        self.label_creditos.pack(side='bottom', anchor='se', padx=10, pady=5)

    def selecionar_pasta(self):
        caminho = filedialog.askdirectory()
        if caminho:
            self.entrada_caminho.delete(0, tk.END)
            self.entrada_caminho.insert(0, caminho)

    def gerar_excel(self):
        diretorio = self.entrada_caminho.get()
        if not os.path.isdir(diretorio):
            messagebox.showerror("Erro", "Selecione uma pasta válida.")
            return

        folder = Path(diretorio)
        
        # Função interna para separar texto e números, permitindo o "Natural Sort"
        def chave_ordenacao_natural(texto):
            return [int(c) if c.isdigit() else c.lower() for c in re.split(r'(\d+)', texto)]
        
        # Ordenação natural idêntica ao Windows Explorer
        arquivos = sorted(
            [f.name for f in folder.iterdir() if f.is_file() and f.name != "_lista_para_renomear.xlsx"],
            key=chave_ordenacao_natural
        )
        
        # ALTERAÇÃO AQUI: Criando a coluna "Novo Nome" totalmente vazia
        df = pd.DataFrame({'Nome Atual': arquivos, 'Novo Nome': [''] * len(arquivos)})
        self.caminho_excel = folder / "_lista_para_renomear.xlsx"
        
        try:
            with pd.ExcelWriter(self.caminho_excel, engine='openpyxl') as writer:
                # 1. ABA PRINCIPAL (Arquivos)
                df.to_excel(writer, index=False, sheet_name='Arquivos')
                worksheet = writer.sheets['Arquivos']

                # Ajuste automático de colunas para aba principal
                for i, col in enumerate(df.columns):
                    if not df.empty:
                        max_len = max(df[col].astype(str).map(len).max(), len(str(col))) + 4
                    else:
                        max_len = len(str(col)) + 4
                        
                    col_letter = chr(65 + i)
                    worksheet.column_dimensions[col_letter].width = max_len

                # 2. SEGUNDA ABA (Modelo)
                workbook = writer.book
                ws_modelo = workbook.create_sheet(title='Modelo')
                
                # Inserindo os cabeçalhos desejados
                ws_modelo.append(['Nome Base', 'Numeração', 'Extensão', 'Concatenado'])
                
                # Ajustando a largura das colunas do modelo
                ws_modelo.column_dimensions['A'].width = 35
                ws_modelo.column_dimensions['B'].width = 15
                ws_modelo.column_dimensions['C'].width = 12
                ws_modelo.column_dimensions['D'].width = 45

                # Preenchendo formatação e fórmulas dinâmicas
                num_linhas = max(50, len(arquivos) + 10) 
                
                for row in range(2, num_linhas + 1):
                    ws_modelo[f'B{row}'].number_format = '@'
                    ws_modelo[f'D{row}'] = f'=A{row}&B{row}&C{row}'

            # Abre a planilha (com as duas abas)
            abrir_arquivo_por_sistema(self.caminho_excel)
            
            self.btn_renomear.pack(pady=10)
            messagebox.showinfo("Excel Gerado", "Planilha gerada com a aba 'Modelo' inclusa.\nEdite, salve e FECHE o Excel antes de prosseguir.")
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro: {e}")

    def finalizar(self):
        try:
            with open(self.caminho_excel, 'a'):
                pass
        except PermissionError:
            messagebox.showerror("Erro de Permissão", "O Excel ainda está aberto! Salve e FECHE o arquivo antes de clicar em Renomear.")
            return
        except Exception as e:
            messagebox.showerror("Erro", f"Não foi possível acessar o arquivo: {e}")
            return

        try:
            df = pd.read_excel(self.caminho_excel, sheet_name='Arquivos')
            
            sucessos, erros = executar_processo_renomeacao(self.entrada_caminho.get(), df)
            
            messagebox.showinfo("Fim", f"Concluído!\nSucessos: {sucessos}\nErros: {erros}")
            
            if self.caminho_excel.exists():
                os.remove(self.caminho_excel)
                print(f"Arquivo temporário {self.caminho_excel.name} removido com sucesso.")

            self.btn_renomear.pack_forget()
            
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um problema: {e}")