# -*- coding: utf-8 -*-
"""
Gerador Automático de Anúncios
--------------------------------
Aplicativo desktop (Tkinter) que gera anúncios prontos para venda de produtos
digitais (jogos, contas, licenças, etc.) a partir de campos simples
preenchidos pelo usuário: Produto, Plataforma, Preço, Inclui e Entrega.

Gera 3 modelos de anúncio com título, descrição, características,
informações importantes e observações - cada um com ordem, tom e
palavras diferentes, para o usuário escolher o que combina mais com o
seu público ou postar todos em canais diferentes.

Autor: Gerado com Claude
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import datetime
import os
import sys


# --------------------------------------------------------------------------- #
#  CONFIGURAÇÃO VISUAL
# --------------------------------------------------------------------------- #

COLORS = {
    "bg":          "#12131a",
    "bg_panel":    "#1b1d29",
    "bg_card":     "#22243333",
    "bg_input":    "#262939",
    "accent":      "#7c5cff",
    "accent_hov":  "#9075ff",
    "accent2":     "#2fd0c9",
    "text":        "#f2f2f7",
    "text_dim":    "#9a9db2",
    "border":      "#33364a",
    "success":     "#33d17a",
}

FONT_FAMILY = "Segoe UI"


def resource_path(relative_path):
    """Resolve caminho de recursos tanto em modo script quanto empacotado (PyInstaller)."""
    try:
        base_path = sys._MEIPASS  # criado pelo PyInstaller em tempo de execução
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)


# --------------------------------------------------------------------------- #
#  GERAÇÃO DE TEXTO DOS ANÚNCIOS (3 MODELOS DIFERENTES)
# --------------------------------------------------------------------------- #

def _fmt(v, fallback="—"):
    v = (v or "").strip()
    return v if v else fallback


def gerar_modelo_1(dados):
    p = dados
    return f"""🎮 {_fmt(p['produto']).upper()} — {_fmt(p['plataforma'])} | {_fmt(p['preco'])}

📝 DESCRIÇÃO
Adquira agora {_fmt(p['produto'])} para {_fmt(p['plataforma'])} e comece a jogar sem complicação. Produto testado, entrega rápida e suporte após a compra.

✅ CARACTERÍSTICAS
• Produto: {_fmt(p['produto'])}
• Plataforma: {_fmt(p['plataforma'])}
• Inclui: {_fmt(p['inclui'])}
• Entrega: {_fmt(p['entrega'])}
• Preço: {_fmt(p['preco'])}

⚠️ INFORMAÇÕES IMPORTANTES
• Produto 100% digital — nada é enviado fisicamente.
• Ativação vinculada à conta informada no momento da compra.
• Qualquer problema é resolvido diretamente com o vendedor.

📌 OBSERVAÇÕES
Em caso de dúvidas sobre compatibilidade ou forma de entrega, chame no privado antes de finalizar a compra."""


def gerar_modelo_2(dados):
    p = dados
    return f"""🔥 OFERTA IMPERDÍVEL: {_fmt(p['produto'])} por apenas {_fmt(p['preco'])}!

📝 SOBRE O PRODUTO
Não perca tempo! {_fmt(p['produto'])} está disponível agora para {_fmt(p['plataforma'])} com um preço que você não vai encontrar em outro lugar. Estoque limitado, garanta o seu antes que acabe.

🎯 O QUE VOCÊ VAI RECEBER
🎮 Jogo/Produto: {_fmt(p['produto'])}
🖥️ Plataforma: {_fmt(p['plataforma'])}
📦 Está incluso: {_fmt(p['inclui'])}
⏱️ Entrega: {_fmt(p['entrega'])}
💰 Valor promocional: {_fmt(p['preco'])}

🔒 GARANTIAS
🔒 Compra 100% segura e com acompanhamento até a ativação.
🔒 Suporte disponível após a entrega.
🔒 Reputação e histórico de vendas à disposição para consulta.

💬 OBSERVAÇÕES FINAIS
Aceito combinações em compras de mais de um item. Chame para negociar!"""


def gerar_modelo_3(dados):
    p = dados
    return f"""{_fmt(p['produto'])}  |  {_fmt(p['plataforma'])}  |  {_fmt(p['preco'])}

DESCRIÇÃO
Apresentamos {_fmt(p['produto'])}, disponível para ativação em {_fmt(p['plataforma'])}. Uma ótima oportunidade para adicionar este título à sua biblioteca com praticidade e segurança.

CARACTERÍSTICAS DO PRODUTO
1. Nome do produto ......... {_fmt(p['produto'])}
2. Plataforma de ativação .. {_fmt(p['plataforma'])}
3. Conteúdo incluso ........ {_fmt(p['inclui'])}
4. Prazo de entrega ........ {_fmt(p['entrega'])}
5. Valor ................... {_fmt(p['preco'])}

INFORMAÇÕES IMPORTANTES
- A ativação é realizada conforme a modalidade do produto (conta própria, conta compartilhada ou chave de licença).
- O funcionamento é garantido conforme descrito neste anúncio.
- Não nos responsabilizamos por uso indevido da conta após a entrega.

OBSERVAÇÕES FINAIS
Para mais detalhes, formas de pagamento ou dúvidas sobre compatibilidade, envie uma mensagem antes de concluir a compra."""


MODELOS = [
    {"nome": "Modelo 1 — Direto e Objetivo", "gerar": gerar_modelo_1},
    {"nome": "Modelo 2 — Persuasivo",        "gerar": gerar_modelo_2},
    {"nome": "Modelo 3 — Profissional",      "gerar": gerar_modelo_3},
]


# --------------------------------------------------------------------------- #
#  WIDGETS AUXILIARES
# --------------------------------------------------------------------------- #

class RoundedButton(tk.Canvas):
    """Botão customizado com cantos arredondados e efeito hover."""

    def __init__(self, master, text, command=None, bg=COLORS["accent"],
                 fg="white", hover=COLORS["accent_hov"], width=160, height=42,
                 font_size=11, bold=True, **kwargs):
        super().__init__(master, width=width, height=height,
                          bg=master["bg"] if isinstance(master, (tk.Frame, tk.Tk)) else COLORS["bg_panel"],
                          highlightthickness=0, **kwargs)
        self.command = command
        self.bg_color = bg
        self.hover_color = hover
        self.width = width
        self.height = height
        self.text = text
        self.font = (FONT_FAMILY, font_size, "bold" if bold else "normal")
        self.fg = fg
        self._draw(bg)
        self.bind("<Button-1>", self._on_click)
        self.bind("<Enter>", lambda e: self._draw(self.hover_color))
        self.bind("<Leave>", lambda e: self._draw(self.bg_color))

    def _round_rect(self, x1, y1, x2, y2, r, **kwargs):
        points = [x1+r, y1, x2-r, y1, x2, y1, x2, y1+r, x2, y2-r, x2, y2,
                  x2-r, y2, x1+r, y2, x1, y2, x1, y2-r, x1, y1+r, x1, y1]
        return self.create_polygon(points, smooth=True, **kwargs)

    def _draw(self, color):
        self.delete("all")
        self._round_rect(2, 2, self.width-2, self.height-2, 14, fill=color, outline="")
        self.create_text(self.width/2, self.height/2, text=self.text,
                          fill=self.fg, font=self.font)

    def _on_click(self, event):
        if self.command:
            self.command()

    def set_enabled(self, enabled):
        if enabled:
            self.bind("<Button-1>", self._on_click)
            self._draw(self.bg_color)
        else:
            self.unbind("<Button-1>")
            self._draw(COLORS["border"])


class LabeledEntry(tk.Frame):
    """Campo de formulário: rótulo + caixa de texto estilizada."""

    def __init__(self, master, label, placeholder="", **kwargs):
        super().__init__(master, bg=COLORS["bg_panel"], **kwargs)
        tk.Label(self, text=label, bg=COLORS["bg_panel"], fg=COLORS["text_dim"],
                  font=(FONT_FAMILY, 10, "bold"), anchor="w").pack(fill="x", pady=(0, 4))

        box = tk.Frame(self, bg=COLORS["bg_input"], highlightthickness=1,
                        highlightbackground=COLORS["border"], highlightcolor=COLORS["accent"])
        box.pack(fill="x")

        self.var = tk.StringVar()
        self.entry = tk.Entry(box, textvariable=self.var, bg=COLORS["bg_input"],
                               fg=COLORS["text"], insertbackground=COLORS["text"],
                               relief="flat", font=(FONT_FAMILY, 11),
                               border=0, highlightthickness=0)
        self.entry.pack(fill="x", padx=10, pady=9)

        self.placeholder = placeholder
        self._placeholder_on = False
        self._set_placeholder()
        self.entry.bind("<FocusIn>", self._clear_placeholder)
        self.entry.bind("<FocusOut>", self._set_placeholder)
        self.entry.bind("<FocusIn>", self._on_focus_in, add="+")
        self.entry.bind("<FocusOut>", self._on_focus_out, add="+")
        self.box = box

    def _on_focus_in(self, e):
        self.box.config(highlightbackground=COLORS["accent"])

    def _on_focus_out(self, e):
        self.box.config(highlightbackground=COLORS["border"])

    def _set_placeholder(self, e=None):
        if not self.var.get():
            self._placeholder_on = True
            self.entry.config(fg=COLORS["text_dim"])
            self.var.set(self.placeholder)

    def _clear_placeholder(self, e=None):
        if self._placeholder_on:
            self._placeholder_on = False
            self.entry.config(fg=COLORS["text"])
            self.var.set("")

    def get(self):
        if self._placeholder_on:
            return ""
        return self.var.get().strip()

    def set(self, value):
        self._placeholder_on = False
        self.entry.config(fg=COLORS["text"])
        self.var.set(value)


# --------------------------------------------------------------------------- #
#  APLICAÇÃO PRINCIPAL
# --------------------------------------------------------------------------- #

class GeradorAnunciosApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gerador Automático de Anúncios")
        self.root.geometry("1180x720")
        self.root.minsize(1020, 640)
        self.root.configure(bg=COLORS["bg"])

        try:
            icon_path = resource_path(os.path.join("assets", "icon.ico"))
            if os.path.exists(icon_path):
                self.root.iconbitmap(icon_path)
        except Exception:
            pass

        self.generated_texts = ["", "", ""]

        self._build_layout()

    # ------------------------------------------------------------------ UI
    def _build_layout(self):
        header = tk.Frame(self.root, bg=COLORS["bg"], height=78)
        header.pack(fill="x", side="top")
        header.pack_propagate(False)

        title_box = tk.Frame(header, bg=COLORS["bg"])
        title_box.pack(side="left", padx=28, pady=10)
        tk.Label(title_box, text="Gerador Automático de Anúncios",
                 bg=COLORS["bg"], fg=COLORS["text"],
                 font=(FONT_FAMILY, 19, "bold")).pack(anchor="w")
        tk.Label(title_box, text="Preencha os dados e gere 3 modelos de anúncio prontos para publicar",
                 bg=COLORS["bg"], fg=COLORS["text_dim"],
                 font=(FONT_FAMILY, 10)).pack(anchor="w")

        body = tk.Frame(self.root, bg=COLORS["bg"])
        body.pack(fill="both", expand=True, padx=24, pady=(4, 20))
        body.columnconfigure(0, weight=0, minsize=340)
        body.columnconfigure(1, weight=1)
        body.rowconfigure(0, weight=1)

        # ---------------- Painel esquerdo: formulário ----------------
        form_panel = tk.Frame(body, bg=COLORS["bg_panel"], highlightthickness=1,
                               highlightbackground=COLORS["border"])
        form_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 18))

        form_inner = tk.Frame(form_panel, bg=COLORS["bg_panel"])
        form_inner.pack(fill="both", expand=True, padx=22, pady=22)

        tk.Label(form_inner, text="DADOS DO PRODUTO", bg=COLORS["bg_panel"],
                 fg=COLORS["accent2"], font=(FONT_FAMILY, 10, "bold")).pack(anchor="w", pady=(0, 14))

        self.f_produto = LabeledEntry(form_inner, "Produto", "Ex: Assassin's Creed Syndicate")
        self.f_produto.pack(fill="x", pady=8)

        self.f_plataforma = LabeledEntry(form_inner, "Plataforma", "Ex: Ubisoft Connect")
        self.f_plataforma.pack(fill="x", pady=8)

        self.f_preco = LabeledEntry(form_inner, "Preço", "Ex: R$ 5,90")
        self.f_preco.pack(fill="x", pady=8)

        self.f_inclui = LabeledEntry(form_inner, "Inclui", "Ex: Jogo completo")
        self.f_inclui.pack(fill="x", pady=8)

        self.f_entrega = LabeledEntry(form_inner, "Entrega", "Ex: Imediata")
        self.f_entrega.pack(fill="x", pady=8)

        # botão gerar
        btn_row = tk.Frame(form_inner, bg=COLORS["bg_panel"])
        btn_row.pack(fill="x", pady=(24, 8))
        self.btn_gerar = RoundedButton(btn_row, "✨ Gerar Anúncios", command=self.gerar_anuncios,
                                        width=280, height=46, font_size=12)
        self.btn_gerar.pack()

        btn_row2 = tk.Frame(form_inner, bg=COLORS["bg_panel"])
        btn_row2.pack(fill="x", pady=(6, 0))
        self.btn_limpar = RoundedButton(btn_row2, "Limpar Campos", command=self.limpar_campos,
                                         bg=COLORS["bg_input"], hover=COLORS["border"],
                                         width=280, height=38, font_size=10, bold=False)
        self.btn_limpar.pack()

        dica = tk.Label(form_inner,
                         text="Dica: preencha todos os campos para um resultado\nmais completo e profissional.",
                         bg=COLORS["bg_panel"], fg=COLORS["text_dim"],
                         font=(FONT_FAMILY, 9), justify="left")
        dica.pack(anchor="w", pady=(24, 0))

        # ---------------- Painel direito: resultados (abas) ----------------
        result_panel = tk.Frame(body, bg=COLORS["bg_panel"], highlightthickness=1,
                                 highlightbackground=COLORS["border"])
        result_panel.grid(row=0, column=1, sticky="nsew")

        result_inner = tk.Frame(result_panel, bg=COLORS["bg_panel"])
        result_inner.pack(fill="both", expand=True, padx=4, pady=4)

        style = ttk.Style()
        style.theme_use("default")
        style.configure("TNotebook", background=COLORS["bg_panel"], borderwidth=0)
        style.configure("TNotebook.Tab", background=COLORS["bg_input"], foreground=COLORS["text_dim"],
                         padding=[16, 10], font=(FONT_FAMILY, 10, "bold"), borderwidth=0)
        style.map("TNotebook.Tab",
                  background=[("selected", COLORS["accent"])],
                  foreground=[("selected", "white")])

        self.notebook = ttk.Notebook(result_inner)
        self.notebook.pack(fill="both", expand=True, padx=14, pady=14)

        self.text_widgets = []
        for modelo in MODELOS:
            tab = tk.Frame(self.notebook, bg=COLORS["bg_panel"])
            self.notebook.add(tab, text=modelo["nome"])

            txt_frame = tk.Frame(tab, bg=COLORS["bg_input"], highlightthickness=1,
                                  highlightbackground=COLORS["border"])
            txt_frame.pack(fill="both", expand=True, pady=(10, 10))

            scrollbar = tk.Scrollbar(txt_frame)
            scrollbar.pack(side="right", fill="y")

            txt = tk.Text(txt_frame, bg=COLORS["bg_input"], fg=COLORS["text"],
                           insertbackground=COLORS["text"], relief="flat",
                           font=("Consolas", 11), wrap="word", padx=16, pady=16,
                           yscrollcommand=scrollbar.set, borderwidth=0, highlightthickness=0)
            txt.pack(fill="both", expand=True)
            scrollbar.config(command=txt.yview)
            txt.insert("1.0", "Preencha os dados à esquerda e clique em \"Gerar Anúncios\"\n"
                               "para ver o resultado aqui.")
            txt.config(state="disabled")
            self.text_widgets.append(txt)

            action_row = tk.Frame(tab, bg=COLORS["bg_panel"])
            action_row.pack(fill="x", pady=(0, 4))
            copy_btn = RoundedButton(action_row, "📋 Copiar", width=130, height=36, font_size=10,
                                      bg=COLORS["bg_input"], hover=COLORS["border"], bold=False,
                                      command=lambda i=len(self.text_widgets)-1: self.copiar(i))
            copy_btn.pack(side="left", padx=(0, 10))
            save_btn = RoundedButton(action_row, "💾 Salvar .txt", width=150, height=36, font_size=10,
                                      bg=COLORS["bg_input"], hover=COLORS["border"], bold=False,
                                      command=lambda i=len(self.text_widgets)-1: self.salvar_um(i))
            save_btn.pack(side="left")

        # rodapé
        footer = tk.Frame(self.root, bg=COLORS["bg"], height=34)
        footer.pack(fill="x", side="bottom")
        self.status_lbl = tk.Label(footer, text="Pronto.", bg=COLORS["bg"], fg=COLORS["text_dim"],
                                    font=(FONT_FAMILY, 9))
        self.status_lbl.pack(side="left", padx=26)

        save_all_btn = RoundedButton(footer, "Salvar todos os modelos", width=210, height=28,
                                      font_size=9, bg=COLORS["bg_input"], hover=COLORS["border"],
                                      bold=False, command=self.salvar_todos)
        save_all_btn.pack(side="right", padx=26, pady=3)

    # ------------------------------------------------------------ ações
    def _coletar_dados(self):
        return {
            "produto": self.f_produto.get(),
            "plataforma": self.f_plataforma.get(),
            "preco": self.f_preco.get(),
            "inclui": self.f_inclui.get(),
            "entrega": self.f_entrega.get(),
        }

    def gerar_anuncios(self):
        dados = self._coletar_dados()
        if not dados["produto"]:
            messagebox.showwarning("Campo obrigatório",
                                    "Informe ao menos o nome do Produto para gerar o anúncio.")
            return

        for i, modelo in enumerate(MODELOS):
            texto = modelo["gerar"](dados)
            self.generated_texts[i] = texto
            txt_widget = self.text_widgets[i]
            txt_widget.config(state="normal")
            txt_widget.delete("1.0", "end")
            txt_widget.insert("1.0", texto)
            txt_widget.config(state="disabled")

        self.status_lbl.config(text=f"3 anúncios gerados às {datetime.datetime.now().strftime('%H:%M:%S')}.")

    def limpar_campos(self):
        for f in (self.f_produto, self.f_plataforma, self.f_preco, self.f_inclui, self.f_entrega):
            f.set("")
            f._set_placeholder()
        self.status_lbl.config(text="Campos limpos.")

    def copiar(self, indice):
        texto = self.generated_texts[indice]
        if not texto:
            messagebox.showinfo("Nada para copiar", "Gere os anúncios antes de copiar.")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(texto)
        self.status_lbl.config(text=f"Modelo {indice + 1} copiado para a área de transferência.")

    def salvar_um(self, indice):
        texto = self.generated_texts[indice]
        if not texto:
            messagebox.showinfo("Nada para salvar", "Gere os anúncios antes de salvar.")
            return
        produto = self.f_produto.get() or "anuncio"
        nome_sugerido = f"{produto.strip().replace(' ', '_')}_modelo{indice+1}.txt"
        caminho = filedialog.asksaveasfilename(defaultextension=".txt",
                                                 initialfile=nome_sugerido,
                                                 filetypes=[("Arquivo de texto", "*.txt")])
        if caminho:
            with open(caminho, "w", encoding="utf-8") as f:
                f.write(texto)
            self.status_lbl.config(text=f"Salvo em: {caminho}")

    def salvar_todos(self):
        if not any(self.generated_texts):
            messagebox.showinfo("Nada para salvar", "Gere os anúncios antes de salvar.")
            return
        produto = self.f_produto.get() or "anuncios"
        pasta = filedialog.askdirectory(title="Escolha a pasta para salvar os 3 modelos")
        if not pasta:
            return
        base = produto.strip().replace(" ", "_") or "anuncio"
        for i, texto in enumerate(self.generated_texts):
            if texto:
                caminho = os.path.join(pasta, f"{base}_modelo{i+1}.txt")
                with open(caminho, "w", encoding="utf-8") as f:
                    f.write(texto)
        self.status_lbl.config(text=f"3 arquivos salvos em: {pasta}")


def main():
    root = tk.Tk()
    app = GeradorAnunciosApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
